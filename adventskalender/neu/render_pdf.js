// Rendert kalender.html zu Adventskalender_Bauanleitung.pdf (optional: Vorschau-PNGs in einen Ordner)
// Aufruf: node render_pdf.js [vorschau-ordner]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + path.join(dir, 'kalender_neu.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(dir, 'Baer_Adventskalender_neu.pdf'), format: 'A4', printBackground: true });
  const out = process.argv[2];
  if (out) {
    const secs = await p.$$('section');
    for (const i of [0, 2, 3, 20, 40]) if (secs[i]) await secs[i].screenshot({ path: path.join(out, `p${i}.png`) });
  }
  console.log('Seiten:', (await p.$$('section')).length);
  await b.close();
})();
