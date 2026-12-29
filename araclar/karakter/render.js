// Kullanım: node render.js girdi.html cikti.png [genislik] [olcek]
const { chromium } = require('playwright');
(async () => {
  const [,, inp, out, w = '1080', s = '2'] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: 800 }, deviceScaleFactor: +s });
  await p.goto('file://' + require('path').resolve(inp));
  await p.waitForTimeout(300);
  await p.screenshot({ path: out, fullPage: true });
  await b.close();
})();
