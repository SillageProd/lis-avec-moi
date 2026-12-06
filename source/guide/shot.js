const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [lang, path, nouv, prenom, moi] of [['fr','','Nouveau','Emma',"C'est moi"],['nl','nl/','Nieuw','Emma','Dat ben ik']]) {
    let c = await b.newContext({ ...devices['iPhone 13'], viewport:{width:390,height:815}, deviceScaleFactor: 2 });
    let p = await c.newPage();
    await p.goto('file:///home/user/lis-avec-moi/' + path + 'index.html');
    await p.waitForTimeout(2000);
    await p.screenshot({ path: `app-${lang}.png` });
    await p.getByText(nouv, {exact:true}).first().click();
    await p.waitForTimeout(800);
    await p.screenshot({ path: `app-${lang}-nouveau.png` });
    await p.fill('#nomProfil', prenom);
    await p.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    const btn = p.getByText(moi).first();
    await btn.scrollIntoViewIfNeeded();
    await p.waitForTimeout(500);
    console.log(lang, JSON.stringify(await btn.boundingBox()));
    await p.screenshot({ path: `app-${lang}-moi.png` });
    await c.close();
    c = await b.newContext({ viewport:{width:1180,height:820}, deviceScaleFactor: 1, isMobile:true, hasTouch:true });
    p = await c.newPage();
    await p.goto('file:///home/user/lis-avec-moi/' + path + 'index.html');
    await p.waitForTimeout(2000);
    await p.screenshot({ path: `app-${lang}-ipad.png` });
    await c.close();
  }
  await b.close();
})();
