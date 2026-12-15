const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ storageState: 'state.json', viewport: { width: 1280, height: 1600 } });
  const p = await ctx.newPage(); const out = [];
  for (const id of process.argv.slice(2)) {
    const u = 'https://contentrewards.com/c/campaigns/' + id;
    try {
      await p.goto(u, { waitUntil: 'networkidle', timeout: 45000 });
      const j = p.getByRole('button', { name: /join campaign/i }).first();
      let joined = 'deja';
      if (await j.count()) { await j.click(); await p.waitForTimeout(5000); joined = 'clic'; }
      for (const sm of await p.getByText(/show more|view all|see all/i).all()) await sm.click().catch(() => {});
      await p.waitForTimeout(1000);
      const txt = (await p.innerText('body')).replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n');
      const links = [...new Set((await p.$$eval('a', as => as.map(a => a.innerText.trim().slice(0, 40) + ' => ' + a.href))).filter(s => !/contentrewards\.com\/(c\/|$)/.test(s.split('=> ')[1])))];
      out.push({ id, joined, txt, links });
      await p.screenshot({ path: 'camp_' + id.slice(0, 8) + '.png', fullPage: true });
    } catch (e) { out.push({ id, err: e.message.slice(0, 200) }); }
  }
  fs.writeFileSync('joined.json', JSON.stringify(out, null, 1));
  await ctx.storageState({ path: 'state.json' }); await b.close();
})();
