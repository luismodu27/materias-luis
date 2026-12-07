/* Renderiza guia-mecanismos.pdf.
 *
 * Dos pasadas: la primera mide en qué página cae cada capítulo y sección, la
 * segunda vuelve a imprimir con esos números ya en el índice. Al final se
 * verifica sobre el PDF definitivo que lo impreso coincida con la realidad
 * (añadir los números podría haber alargado el índice y desplazado todo).
 */
import { chromium } from 'playwright';
import { writeFileSync, readFileSync } from 'fs';
import { execFileSync } from 'child_process';

const HERE = '/tmp/claude-0/-home-user-materias-luis/cec7bd29-9d03-5112-b5fd-13f6a2b78ffa/scratchpad/build';
const OUTPDF = '/home/user/materias-luis/mecanismos/guia-mecanismos.pdf';
const { getDocument } = await import('pdfjs-dist/legacy/build/pdf.mjs');

const FOOTER = `<div style="width:100%;font-family:Helvetica,Arial,sans-serif;font-size:7.5px;
  color:#8A98A2;padding:0 18mm;display:flex;justify-content:space-between;align-items:center;">
  <span>Mecanismos — Guía completa · Ingeniería Mecatrónica</span>
  <span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;

async function render(out) {
  const b = await chromium.launch({ executablePath:'/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
  const p = await b.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + HERE + '/print.html', { waitUntil:'load', timeout:120000 });
  await p.waitForFunction(() => document.title === 'listo', null, { timeout:180000 });
  const stats = await p.evaluate(() => ({
    tex: document.querySelectorAll('.tex').length,
    sinRenderizar: document.querySelectorAll('.tex:not(:has(.katex))').length,
    solucionesAbiertas: [...document.querySelectorAll('details')].filter(d => d.open).length,
    soluciones: document.querySelectorAll('details').length,
  }));
  await p.pdf({ path: out, format:'Letter', printBackground:true,
    displayHeaderFooter:true, headerTemplate:'<span></span>', footerTemplate:FOOTER,
    margin:{ top:'16mm', bottom:'14mm', left:'18mm', right:'18mm' } });
  await b.close();
  if (errs.length) console.log('  ERRORES JS:', errs.slice(0, 3));
  return stats;
}

/* Normaliza igual el título y el texto extraído: KaTeX dibuja los símbolos
 * como glifos sueltos, así que compararlos en crudo falla. */
const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '')
                   .replace(/[^a-zA-Z0-9 ]+/g, ' ').replace(/\s+/g, ' ')
                   .trim().toLowerCase();

async function mapear(pdfPath) {
  const doc = await getDocument({ data:new Uint8Array(readFileSync(pdfPath)),
                                  useSystemFonts:true }).promise;
  const texto = [];
  for (let i = 1; i <= doc.numPages; i++) {
    const tc = await (await doc.getPage(i)).getTextContent();
    texto.push(tc.items.map(x => x.str).join(' ').replace(/\s+/g, ' '));
  }
  // Los capítulos llevan un marcador ⟦id⟧ único e invisible. Va a 1px, así que
  // pdfjs lo extrae glifo por glifo: hay que quitarle los espacios intercalados.
  const map = {}, inicio = {};
  texto.forEach((t, k) => {
    for (const m of t.matchAll(/⟦([^⟧]+)⟧/g)) {
      const id = m[1].replace(/\s+/g, '');
      if (id.includes('--')) {                       // marcador de sección
        if (map[id] === undefined) map[id] = k + 1;
      } else if (inicio[id] === undefined) {         // marcador de capítulo
        inicio[id] = k + 1; map['ch-' + id] = k + 1;
      }
    }
  });
  const faltan = JSON.parse(readFileSync(HERE + '/toc.json', 'utf8'))
    .map(([c]) => c).filter(c => inicio[c] === undefined);
  if (faltan.length) throw new Error('capítulos sin marcador: ' + faltan.join(', '));

  // Todo (capítulos y secciones) se ubica por marcador: no hay emparejamiento
  // por texto, así que no puede haber falsos positivos.
  const nav = JSON.parse(readFileSync(HERE + '/toc.json', 'utf8'));
  const perdidas = [];
  for (const [cid, secs] of nav)
    for (const [t, id] of secs)
      if (map[id] === undefined) perdidas.push(`${cid} · ${t}`);

  const normPag = texto.map(norm);
  const vacias = normPag.map((t, i) => [i + 1, t.length]).filter(([, l]) => l < 25);
  return { map, perdidas, paginas: doc.numPages, vacias };
}

// --- pasada 1: medir -----------------------------------------------------
console.log('pasada 1 · midiendo …');
console.log(' ', await render(HERE + '/pass1.pdf'));
const r1 = await mapear(HERE + '/pass1.pdf');
console.log('  páginas: %d · entradas ubicadas: %d · sin ubicar: %d',
            r1.paginas, Object.keys(r1.map).length, r1.perdidas.length);
if (r1.perdidas.length) console.log('  sin ubicar:', r1.perdidas);
writeFileSync(HERE + '/paginas.json', JSON.stringify(r1.map, null, 1));

// --- pasada 2: imprimir con los números ----------------------------------
console.log('pasada 2 · imprimiendo …');
execFileSync('python3', [HERE + '/build_pdf.py'], { cwd: HERE, stdio:'ignore' });
console.log(' ', await render(OUTPDF));

// --- verificación sobre el PDF definitivo --------------------------------
const r2 = await mapear(OUTPDF);
const impreso = JSON.parse(readFileSync(HERE + '/paginas.json', 'utf8'));
const desajuste = Object.keys(impreso)
  .filter(k => r2.map[k] !== undefined && r2.map[k] !== impreso[k])
  .map(k => `${k}: dice ${impreso[k]}, está en ${r2.map[k]}`);

console.log('\n=== PDF final ===');
console.log('páginas:', r2.paginas, r2.paginas === r1.paginas ? '(estable)' : '(¡CAMBIÓ!)');
console.log('entradas del índice con número:', Object.keys(impreso).length, 'de',
            Object.keys(r2.map).length + r2.perdidas.length);
console.log('números desajustados:', desajuste.length ? desajuste : 'ninguno ✓');
console.log('páginas vacías:', r2.vacias.length ? r2.vacias : 'ninguna ✓');
