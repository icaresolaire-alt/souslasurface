// Soumet tous les posts « eligible » des comptes reliés, chacun sur sa campagne selon la mention dans la légende.
// usage : node submit_all.js [minutes d'attente max, défaut 20]  -> boucle chaque minute tant que des posts récents ne sont pas encore visibles
const { chromium } = require('playwright');
const MAP = [[/@primevideosportfr/i, '214bf1e1-be34-4cb0-be20-2fff2e2c9c35', 'NBA'], [/@arthurtvlive/i, '6e9ca548-f36c-42c2-abc0-61f89b4b53ba', 'GTA'], [/@spyro/i, 'c984f91a-b831-4be3-a2f6-fb50def82e1c', 'Spyro'], [/@duneawakening/i, '2f60ac08-22f0-4143-ac1d-6c63083eb2d0', 'Dune'], [/@callofdutyfr/i, '18496202-6029-4a29-a44c-9fc33678fcb9', 'CoD'], [/@coinbase/i,'736e22e1-bc63-4ff7-b6d2-679db5414744','LoL-Coinbase'],[/Pre-order or Wishlist/i,'aa0b3e29-0080-42c8-9e0d-a1cce1d3a738','STH-Minami'],[/@sth_game/i,'a41d2260-f9c7-4af3-9c69-a6cc9b13ce91','STH'],[/#DMZ\b/,'a3402d4f-c615-4805-b5b4-b00fa3572d99','DMZ'],[/#mcoc\b/i, 'a6a8334d-0430-4f01-bf53-cc6abef7068d', 'MCOC']];
(async () => {
  const deadline = Date.now() + (+(process.argv[2] || 20)) * 60000;
  const b = await chromium.launch(); const ctx = await b.newContext({ storageState: 'state.json', viewport: { width: 1280, height: 1400 } });
  const p = await ctx.newPage();
  let net = ''; p.on('response', async r => { if (/api\/submission\/submissions$/.test(r.url()) && r.request().method() === 'POST') { try { net = r.status() + ' ' + (await r.text()).slice(0, 200); } catch (e) {} } });
  const done = new Set(); let fails = 0;
  while (Date.now() < deadline) {
    let pending = 0;
    for (const [re, camp, name] of MAP) {
      await p.goto('https://contentrewards.com/c/campaigns/' + camp, { waitUntil: 'networkidle', timeout: 45000 }).catch(() => {});
      if (/login/.test(p.url())) { console.log('ECHEC session expirée'); process.exit(2); }
      const cand = await p.evaluate(async c => (await fetch('/api/submission/submissions/candidate-videos?campaignId=' + c)).json(), camp).catch(() => ({}));
      const acc = Object.fromEntries(((cand.data || {}).accounts || []).map(a => [a.id, a.handle]));
      for (const v of ((cand.data || {}).videos || [])) {
        if (!re.test(v.title || '') || done.has(v.postId)) continue;
        if (v.state !== 'eligible') continue;
        const link = v.platform === 'youtube' ? `https://www.youtube.com/shorts/${v.postId}` : v.platform === 'instagram' ? `https://www.instagram.com/reel/${v.postId}/` : `https://www.tiktok.com/@${acc[v.accountId]}/video/${v.postId}`;
        net = '';
        await p.getByRole('button', { name: /submit clip/i }).first().click(); await p.waitForTimeout(2500);
        await p.locator('input[type=url]').first().fill(link); await p.waitForTimeout(3000);
        const cb = p.locator('input[type=checkbox]').last(); if (!(await cb.isChecked())) await cb.check({ force: true }).catch(() => {});
        await p.getByRole('button', { name: /^submit clip$/i }).last().click();
        for (let i = 0; i < 30 && !net; i++) await p.waitForTimeout(2000);
        const ok = /^2\d\d/.test(net);
        console.log(ok ? 'OK' : 'ECHEC', name, v.platform, acc[v.accountId], v.postId, (v.title || '').slice(0, 40), ok ? '' : net);
        if (ok) done.add(v.postId); else fails++;
        await p.goto('https://contentrewards.com/c/campaigns/' + camp, { waitUntil: 'networkidle', timeout: 45000 }).catch(() => {});
      }
    }
    if (process.argv[3] === 'once') break;
    await p.waitForTimeout(60000);
    if (done.size && Date.now() > deadline - 60000) break;
  }
  console.log('soumis :', done.size, 'échecs :', fails);
  await ctx.storageState({ path: 'state.json' }); await b.close();
})();
