// Kullanım: node katman.js svg_klasoru png_klasoru  (şeffaf arka planlı katman görüntüleri)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [,, inDir, outDir] = process.argv; fs.mkdirSync(outDir, { recursive: true });
  const files = fs.readdirSync(inDir).filter(f => f.endsWith('.svg')).sort();
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, 'base_t.html')); await p.evaluate(() => document.fonts.ready);
  for (const f of files) {
    const svg = fs.readFileSync(path.join(inDir, f), 'utf8');
    await p.evaluate(s => { document.getElementById('s').innerHTML = s; }, svg);
    await p.screenshot({ path: path.join(outDir, f.replace('.svg', '.png')), omitBackground: true, clip: { x: 0, y: 0, width: 1080, height: 1920 } });
  }
  await b.close();
})();
