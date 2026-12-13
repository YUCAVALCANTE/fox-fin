// Gera as cópias estáticas da Fox a partir de js/jogo/mascote.js:
//  - ferramentas/raposa.svg.inc (usada pela ementa, via gerar_pagina.py)
//  - o <symbol id="raposa-fox"> do index.html (retrato da marca e certificado)
// Uso, com o repositório servido em http://localhost:8000/:  node ferramentas/extrair_raposa.mjs [url]
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync } from 'node:fs';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const BASE = (process.argv[2] || 'http://localhost:8000/').replace(/\/?$/, '/');
const b = await pw.chromium.launch();
const p = await b.newPage();
await p.goto(BASE + '404.html');
const corpo = await p.evaluate(async () => {
  const { foxAnimado } = await import('/js/jogo/mascote.js'.replace(/^\//, location.pathname.replace(/[^/]*$/, '')));
  const f = foxAnimado({ tamanho: 'medio' });
  f.el.querySelectorAll('[class]').forEach(n => n.removeAttribute('class'));
  return [...f.el.childNodes].map(n => n.outerHTML).join('');
});
await b.close();
const ids = (txt, pre) => txt.replace(/fx\d+-/g, `${pre}-`);
const inc = 'ferramentas/raposa.svg.inc';
writeFileSync(inc, '<!-- Gerado por ferramentas/extrair_raposa.mjs a partir de js/jogo/mascote.js (desenho da Fox, sem animação). CC BY-NC-SA 4.0 -->\n' + ids(corpo, 'rpe') + '\n');
const html = readFileSync('index.html', 'utf8');
const novo = html.replace(/(<symbol id="raposa-fox" viewBox="84 14 230 276">)[\s\S]*?(<\/symbol>)/, `$1${ids(corpo, 'rps')}$2`);
if (novo === html) throw new Error('symbol raposa-fox não encontrado');
writeFileSync('index.html', novo);
console.log('raposa.svg.inc e index.html atualizados');
