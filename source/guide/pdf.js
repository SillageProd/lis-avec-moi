const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const [f, o] of [['guide-fr.html','Guide-installation-Lis-avec-moi.pdf'],['gids-nl.html','Handleiding-installatie-Lees-met-mij.pdf']]) {
    await p.goto('file:///home/user/guide-src/out/' + f);
    await p.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
    await p.waitForTimeout(1500);
    await p.pdf({ path: 'out/' + o, format: 'A4', printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
})();
