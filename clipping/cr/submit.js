const { chromium } = require('playwright');
(async () => {
  const [camp, link] = process.argv.slice(2);
  const b = await chromium.launch(); const ctx = await b.newContext({ storageState: 'state.json', viewport: { width: 1280, height: 1400 } });
  const p = await ctx.newPage(); p.on('response', async r => { if (r.request().method() !== 'GET' && /contentrewards/.test(r.url())) { let b = ''; try { b = (await r.text()).slice(0, 300); } catch (e) {} console.log('NET', r.status(), r.request().method(), r.url().slice(0, 110), b.replace(/\s+/g, ' ')); } });
  await p.goto('https://contentrewards.com/c/campaigns/' + camp, { waitUntil: 'networkidle', timeout: 45000 });
  await p.getByRole('button', { name: /submit clip/i }).first().click(); await p.waitForTimeout(2500);
  const inp = p.locator('input[type=url]').first();
  await inp.fill(link); await p.waitForTimeout(4000);
  const scope = inp.locator('xpath=ancestor::*[self::form or @role="dialog"][1]');
  console.log('AVANT:', (await scope.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 900));
  const cb = scope.locator('input[type=checkbox]').first();
  if (await cb.count() && !(await cb.isChecked())) await cb.check({ force: true }).catch(e => console.log('cb', e.message.slice(0, 80)));
  await p.screenshot({ path: 'submit_before.png' });
  await scope.getByRole('button', { name: /^submit clip$/i }).last().click();
  for (let i = 0; i < 45; i++) { await p.waitForTimeout(2000); const t = await p.locator('[role=dialog]').allInnerTexts(); if (!t.join(' ').includes('Submitting')) break; }
  await p.screenshot({ path: 'submit_after.png' });
  console.log('APRES:', (await p.locator('[role=dialog], [role=alert], [data-sonner-toast]').allInnerTexts()).join(' | ').replace(/\s+/g, ' ').slice(0, 900));
  await p.goto('https://contentrewards.com/c/submissions', { waitUntil: 'networkidle', timeout: 45000 });
  console.log('SUBMISSIONS:', (await p.innerText('main').catch(() => '')).replace(/\s+/g, ' ').slice(0, 900));
  await ctx.storageState({ path: 'state.json' }); await b.close();
})();
