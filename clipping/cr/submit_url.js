// Soumet un lien précis sur une campagne : node submit_url.js <campaignId> <url>
const { chromium } = require('playwright');
(async () => {
  const [camp, link] = process.argv.slice(2);
  const b = await chromium.launch(); const ctx = await b.newContext({ storageState: 'state.json', viewport: { width: 1280, height: 1400 } });
  const p = await ctx.newPage();
  let net = ''; p.on('response', async r => { if (/api\/submission\/submissions$/.test(r.url()) && r.request().method() === 'POST') { try { net = r.status() + ' ' + (await r.text()).slice(0, 300); } catch (e) {} } });
  await p.goto('https://contentrewards.com/c/campaigns/' + camp, { waitUntil: 'networkidle', timeout: 45000 }).catch(() => {});
  await p.getByRole('button', { name: /submit clip/i }).first().click(); await p.waitForTimeout(2500);
  const hold = p.getByRole('button', { name: /hold to confirm/i }).first();
  if (await hold.isVisible().catch(() => false)) {
    const bb = await hold.boundingBox();
    if (bb) { await p.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.mouse.down(); await p.waitForTimeout(1800); await p.mouse.up(); await p.waitForTimeout(2500); }
  }
  await p.locator('input[type=url]').first().fill(link); await p.waitForTimeout(4000);
  await p.screenshot({ path: '/tmp/claude-0/-home-claude-souslasurface/de0968e3-f9b5-528a-a30b-548a9e8ff8b1/scratchpad/suburl.png' });
  const cb = p.locator('input[type=checkbox]').last(); if (!(await cb.isChecked().catch(()=>true))) await cb.check({ force: true }).catch(() => {});
  await p.getByRole('button', { name: /^submit clip$/i }).last().click().catch(e => console.log('clic', e.message.slice(0,100)));
  for (let i = 0; i < 20 && !net; i++) await p.waitForTimeout(2000);
  console.log(/^2\d\d/.test(net) ? 'OK' : 'ECHEC', link, net);
  if (!net) { const t = await p.locator('body').innerText(); console.log(t.slice(0, 600)); }
  await ctx.storageState({ path: 'state.json' }); await b.close();
})();
