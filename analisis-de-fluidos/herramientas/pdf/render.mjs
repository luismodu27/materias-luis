import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';

const DIR = path.dirname(new URL(import.meta.url).pathname);
const EXEC = '/opt/pw-browsers/chromium-1194/chrome-linux/chrome';

const MARGIN = { top: '18mm', bottom: '22mm', left: '22mm', right: '22mm' };

const FOOTER = `
<div style="width:100%;box-sizing:border-box;padding:0 22mm;font-family:'DejaVu Sans Mono',monospace;
            font-size:8px;color:#6B7A80;letter-spacing:.06em;display:flex;justify-content:space-between;">
  <span>ANÁLISIS DE FLUIDOS · GUÍA COMPLETA</span>
  <span class="pageNumber" style="font-weight:700;color:#10181C;"></span>
</div>`;
const EMPTY = '<div></div>';

async function render(browser, file, out, footer) {
  const page = await browser.newPage();
  const errs = [];
  page.on('pageerror', e => errs.push(String(e)));
  await page.goto('file://' + path.join(DIR, file), { waitUntil: 'load' });
  await page.emulateMedia({ media: 'print' });
  await page.waitForTimeout(400);
  // detectar desbordes horizontales
  const over = await page.evaluate(() => {
    const w = document.documentElement.clientWidth;
    const bad = [];
    document.querySelectorAll('pre,table,h1,h2,h3,p,div').forEach(el => {
      if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0) {
        bad.push({ tag: el.tagName, cls: el.className, sw: el.scrollWidth, cw: el.clientWidth,
                   txt: (el.textContent || '').trim().slice(0, 60) });
      }
    });
    return bad.slice(0, 25);
  });
  await page.pdf({
    path: path.join(DIR, out), format: 'Letter', margin: MARGIN,
    printBackground: true, displayHeaderFooter: true,
    headerTemplate: EMPTY, footerTemplate: footer ? FOOTER : EMPTY,
  });
  await page.close();
  return { errs, over };
}

const browser = await chromium.launch({ executablePath: EXEC });
const which = process.argv[2] || 'body';

if (which === 'body') {
  const r = await render(browser, 'body.html', 'body.pdf', true);
  console.log('errores JS:', r.errs.length ? r.errs : 'ninguno');
  console.log('desbordes horizontales:', r.over.length);
  r.over.forEach(o => console.log('   ', o.tag, o.cls, o.sw + '>' + o.cw, '|', o.txt));

  // --- mapear marcadores -> página ---
  const pdfjs = await import('pdfjs-dist/legacy/build/pdf.mjs');
  const data = new Uint8Array(fs.readFileSync(path.join(DIR, 'body.pdf')));
  const doc = await pdfjs.getDocument({ data, useSystemFonts: true }).promise;
  const toc = JSON.parse(fs.readFileSync(path.join(DIR, 'toc.json'), 'utf8'));
  const wanted = toc.map(e => e.id.replace(/[^A-Za-z0-9]/g, ''));
  const map = {};
  for (let i = 1; i <= doc.numPages; i++) {
    const pg = await doc.getPage(i);
    const tc = await pg.getTextContent();
    const flat = tc.items.map(it => it.str).join('').replace(/\s+/g, '');
    for (const w of wanted) {
      if (!(w in map) && flat.includes('Z' + w + 'Z')) map[w] = i;
    }
  }
  const falta = wanted.filter(w => !(w in map));
  if (falta.length) console.log('  ⚠ marcadores no hallados:', falta);
  fs.writeFileSync(path.join(DIR, 'pagemap.json'), JSON.stringify(map));
  console.log('páginas del cuerpo:', doc.numPages, '· marcadores localizados:', Object.keys(map).length);
} else {
  const r = await render(browser, 'front.html', 'front.pdf', false);
  console.log('front · errores:', r.errs.length ? r.errs : 'ninguno', '· desbordes:', r.over.length);
  const { PDFDocument } = await import('pdf-lib');
  const outDoc = await PDFDocument.create();
  for (const f of ['front.pdf', 'body.pdf']) {
    const src = await PDFDocument.load(fs.readFileSync(path.join(DIR, f)));
    const pages = await outDoc.copyPages(src, src.getPageIndices());
    pages.forEach(p => outDoc.addPage(p));
  }
  outDoc.setTitle('Análisis de Fluidos — Guía completa');
  outDoc.setSubject('Guía de estudio de Análisis de Fluidos · Ingeniería Mecatrónica, 5° semestre (TecNM)');
  outDoc.setKeywords(['mecánica de fluidos', 'mecatrónica', 'TecNM', 'guía de estudio',
                      'Bernoulli', 'Moody', 'bombas', 'NPSH']);
  outDoc.setCreator('Guía de estudio — Análisis de Fluidos');
  const bytes = await outDoc.save();
  fs.writeFileSync(path.join(DIR, 'Analisis-de-Fluidos-Guia-Completa.pdf'), bytes);
  console.log('PDF final:', outDoc.getPageCount(), 'páginas');
}
await browser.close();
