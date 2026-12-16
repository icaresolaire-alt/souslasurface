// Soumission robuste : c'est Content Rewards lui-même qui donne la liste des posts récents du compte
// (API candidate-videos), donc plus besoin du lien Metricool.
// usage : node autosubmit.js <id campagne> "<fragment de légende>" [minutes max d'attente, défaut 24]
const { chromium } = require('playwright');
(async () => {
  const [camp, frag, maxMin] = process.argv.slice(2);
  const deadline = Date.now() + (+(maxMin || 24)) * 60000;
  const b = await chromium.launch(); const ctx = await b.newContext({ storageState: 'state.json', viewport: { width: 1280, height: 1400 } });
  const p = await ctx.newPage();
  let net = '';
  p.on('response', async r => { if (/api\/submission\/submissions$/.test(r.url()) && r.request().method() === 'POST') { try { net = r.status() + ' ' + (await r.text()).slice(0, 300); } catch (e) {} } });
  const url = 'https://contentrewards.com/c/campaigns/' + camp;
  let done = false, lastState = '';
  while (!done && Date.now() < deadline) {
    await p.goto(url, { waitUntil: 'networkidle', timeout: 45000 }).catch(() => {});
    if (/login/.test(p.url())) { console.log('ECHEC session expirée'); break; }
    const cand = await p.evaluate(async c => { const r = await fetch('/api/submission/submissions/candidate-videos?campaignId=' + c); return r.json(); }, camp).catch(e => ({ err: e.message }));
    const vids = (cand.data && cand.data.videos) || [];
    const accounts = Object.fromEntries(((cand.data && cand.data.accounts) || []).map(a => [a.id, a.handle]));
    const v = vids.find(x => (x.title || '').toLowerCase().includes(frag.toLowerCase()));
    lastState = v ? v.state : 'absent (' + vids.length + ' posts vus)';
    console.log(new Date().toISOString().slice(11, 19), 'état :', lastState, v ? v.postId : '');
    if (v && /submitted|already/.test(v.state)) { console.log('OK déjà soumis'); done = true; break; }
    if (v && !/too_old|expired/.test(v.state)) {
      const link = v.platform === 'tiktok' ? `https://www.tiktok.com/@${accounts[v.accountId]}/video/${v.postId}` : null;
      if (!link) { console.log('ECHEC plateforme non gérée', v.platform); break; }
      net = '';
      await p.getByRole('button', { name: /submit clip/i }).first().click(); await p.waitForTimeout(2500);
      const inp = p.locator('input[type=url]').first(); await inp.fill(link); await p.waitForTimeout(3000);
      const cb = p.locator('input[type=checkbox]').last();
      if (!(await cb.isChecked())) await cb.check({ force: true }).catch(() => {});
      await p.getByRole('button', { name: /^submit clip$/i }).last().click();
      for (let i = 0; i < 30 && !net; i++) await p.waitForTimeout(2000);
      console.log('réponse :', net || 'aucune');
      if (/^2\d\d/.test(net)) { console.log('OK soumis', link); done = true; break; }
    }
    if (v && /too_old|expired/.test(v.state)) { console.log('ECHEC fenêtre dépassée'); break; }
    await p.waitForTimeout(60000);
  }
  if (!done) console.log('ECHEC non soumis, dernier état :', lastState);
  await ctx.storageState({ path: 'state.json' }); await b.close();
  process.exit(done ? 0 : 1);
})();
