const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const ctx = await chromium.launchPersistentContext('/root/.cr/profile', { viewport: { width: 1280, height: 900 } });
  const p = ctx.pages()[0] || await ctx.newPage();
  const log = s => fs.appendFileSync('status.txt', s + '\n');
  try {
    await p.goto('https://contentrewards.com/login?role=creator', { waitUntil: 'networkidle', timeout: 45000 });
    await p.fill('input[type=email]', process.argv[2]);
    await p.click('button[type=submit]');
    await p.waitForTimeout(4000);
    await p.screenshot({ path: 'after_send.png' });
    log('SENT ' + (await p.innerText('body')).replace(/\s+/g, ' ').slice(0, 300));
    let code = null;
    for (let i = 0; i < 900 && !code; i++) { if (fs.existsSync('code.txt')) code = fs.readFileSync('code.txt', 'utf8').trim(); else await p.waitForTimeout(1000); }
    if (!code) { log('TIMEOUT'); await ctx.close(); return; }
    const inputs = await p.$$('input');
    if (inputs.length >= 6) { for (let i = 0; i < 6; i++) await inputs[i].fill(code[i]); }
    else { await inputs[inputs.length - 1].click(); await p.keyboard.type(code, { delay: 80 }); }
    await p.waitForTimeout(1500);
    const btn = await p.$('button[type=submit]'); if (btn) await btn.click().catch(() => {});
    await p.waitForTimeout(7000);
    await p.screenshot({ path: 'after_code.png' });
    log('AFTER ' + p.url() + ' ' + (await p.innerText('body')).replace(/\s+/g, ' ').slice(0, 400));
    await ctx.storageState({ path: 'state.json' });
    log('DONE');
  } catch (e) { log('ERR ' + e.message.slice(0, 300)); }
  await ctx.close();
})();
