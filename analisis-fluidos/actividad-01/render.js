// Uso: node render.js entrada.html salida.pdf [pie_html]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [entrada, salida, pie] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setContent(fs.readFileSync(entrada, 'utf8'), { waitUntil: 'load' });
  const o = { path: salida, format: 'Letter', printBackground: true, preferCSSPageSize: true };
  if (pie) Object.assign(o, { displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: pie });
  await p.pdf(o); await b.close();
})();
