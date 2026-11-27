// Rendert kalender_a6.html -> Baer_Adventskalender_A6.pdf ; optional Vorschau-PNGs: node render_a6.js <ordner>
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + path.join(__dirname, 'kalender_a6.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, 'Baer_Adventskalender_A6.pdf'), format: 'A4', printBackground: true });
  const out = process.argv[2];
  if (out) {
    const s = await p.$$('section');
    for (const i of [0, 1, 12, 20]) if (s[i]) await s[i].screenshot({ path: path.join(out, `a6_${i}.png`) });
  }
  await b.close();
})();
