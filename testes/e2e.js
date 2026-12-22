// Testes da página no Chromium.
// Uso: python3 -m http.server 8765 &  node testes/e2e.js http://localhost:8765/
const { chromium, devices } = require('playwright');
const fs = require('fs');
const path = require('path');

const BASE = process.argv[2] || 'http://localhost:8765/';
const EMENTA = BASE + 'ementa/'; // a raiz abre o jogo; a página da ementa mora em /ementa/
const RAIZ = path.resolve(__dirname, '..');
const JOGO = JSON.parse(fs.readFileSync(path.join(RAIZ, 'conteudo', 'mundos.json'), 'utf8'));
const NAULAS = JOGO.mundos.reduce((s, m) => s + m.missoes.length, 0);
let falhas = 0;
function ok(cond, msg) {
  if (cond) console.log('  ok  ' + msg);
  else { falhas++; console.log('  FALHOU  ' + msg); }
}

(async () => {
  const b = await chromium.launch();

  console.log('Arquivos e configuração');
  const html = fs.readFileSync(path.join(RAIZ, 'ementa', 'index.html'), 'utf8');
  const manifesto = JSON.parse(fs.readFileSync(path.join(RAIZ, 'manifest.webmanifest'), 'utf8'));
  ok(manifesto.icons.every(i => fs.existsSync(path.join(RAIZ, i.src))), 'todos os ícones do manifest existem');
  const locais = [...html.matchAll(/(?:href|src)="([^"#:?]+?)(?:#[^"]*)?"/g)].map(m => m[1]).filter(u => !u.startsWith('/'));
  ok(locais.every(u => fs.existsSync(path.join(RAIZ, 'ementa', u))), 'todos os arquivos referenciados pela página existem');
  ok(!/<script>(?!\s*$)/.test(html.replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/, '')), 'nenhum script inline (CSP)');
  ok(!/style="/.test(html), 'nenhum estilo inline (CSP)');
  const ld = JSON.parse(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/.exec(html)[1]);
  ok(ld['@type'] === 'Course' && ld.syllabusSections.length === 20 && ld.isAccessibleForFree, 'JSON-LD Course válido, com os 20 mundos e gratuito');
  ok(/<h1[^>]*>[\s\S]*Curso de modelagem financeira e Excel grátis/.test(html), 'o <h1> tem a busca principal (SEO)');
  ok(/<title>[^<]{20,62}<\/title>/.test(html), 'título com até ~60 caracteres');

  console.log('Desktop');
  const p = await b.newPage({ viewport: { width: 1366, height: 860 }, locale: 'pt-BR' });
  const erros = [];
  p.on('console', m => { if (m.type() === 'error') erros.push(m.text()); });
  p.on('pageerror', e => erros.push(e.message));
  await p.goto(EMENTA);
  await p.waitForTimeout(800);
  await p.keyboard.press('Tab');
  ok((await p.evaluate(() => document.activeElement.className)) === 'pular', 'o primeiro Tab leva ao link "Pular para o conteúdo"');
  ok((await p.locator('.mundo').count()) === 20, 'a ementa mostra os 20 mundos');
  ok((await p.locator('.ato').count()) === 4, 'os 4 atos aparecem');
  ok((await p.locator('.mundo[data-mvp]').count()) === JOGO.mundos.length, `os ${JOGO.mundos.length} mundos jogáveis estão marcados`);
  ok((await p.locator('.etapa').count()) === 6, 'o ciclo tem as 6 etapas');
  const semPar = await p.evaluate(() => [...document.querySelectorAll('[data-pt]')].filter(e => !e.hasAttribute('data-en')).length);
  ok(semPar === 0, 'todo texto em PT tem versão em EN');
  const filhos = await p.evaluate(() => [...document.querySelectorAll('[data-pt]')].filter(e => e.children.length).length);
  ok(filhos === 0, 'elementos traduzidos não têm filhos (a troca de idioma não apaga marcação)');
  ok(await p.evaluate(() => document.documentElement.lang) === 'pt-BR', 'abre em português num navegador em português');

  console.log('Seções do Fox.fin');
  ok((await p.locator('.entrega').count()) === 7, 'as 7 entregas do projeto final aparecem');
  ok((await p.locator('.tabela-local tbody tr').count()) === 4, 'a tabela Brasil × EUA tem 4 linhas');
  ok((await p.locator('.aulas-abertas li').count()) === NAULAS, `a ementa lista as ${NAULAS} aulas abertas`);
  ok((await p.locator('.prancha .raposa').count()) === 1, 'a Fox aparece na ilustração do topo');

  await p.click('#b-idioma');
  ok(await p.evaluate(() => document.documentElement.lang) === 'en', 'o botão troca para inglês');
  ok((await p.textContent('#ementa-tit')) === 'Twenty worlds in four acts', 'títulos mudam de idioma');
  ok((await p.getAttribute('#b-idioma', 'aria-label')) === 'PT: Mudar para português', 'o botão de idioma tem rótulo acessível');
  await p.reload();
  ok(await p.evaluate(() => document.documentElement.lang) === 'en', 'a escolha de idioma é lembrada');
  await p.click('#b-idioma');

  await p.click('#b-movimento');
  ok((await p.getAttribute('#b-movimento', 'aria-pressed')) === 'true', 'o botão pausa as animações');
  ok(await p.evaluate(() => document.documentElement.classList.contains('parado')), 'a página entra no modo parado');
  await p.click('#b-movimento');

  ok(erros.length === 0, 'sem erros no console' + (erros.length ? ': ' + erros.join(' | ') : ''));

  console.log('Celular');
  const ctx = await b.newContext({ ...devices['Pixel 7'], locale: 'pt-BR' });
  const m = await ctx.newPage();
  await m.goto(EMENTA);
  await m.waitForTimeout(500);
  const transborda = await m.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok(transborda <= 0, 'sem rolagem horizontal no celular');
  await ctx.close();

  console.log('Movimento reduzido');
  const ctxR = await b.newContext({ reducedMotion: 'reduce', locale: 'pt-BR' });
  const r = await ctxR.newPage();
  await r.goto(EMENTA);
  await r.waitForTimeout(300);
  ok(await r.evaluate(() => document.documentElement.classList.contains('parado')), 'com "reduzir movimento" a página já abre parada');
  const ocultos = await r.evaluate(() => [...document.querySelectorAll('.revela')].filter(e => getComputedStyle(e).opacity !== '1').length);
  ok(ocultos === 0, 'com "reduzir movimento" todo conteúdo fica visível sem animação');
  await ctxR.close();

  console.log('404');
  const e = await b.newPage();
  const resp = await e.goto(BASE + '404.html');
  ok(resp.ok() && (await e.textContent('h1')).includes('encontrada'), 'a página 404 abre');

  await b.close();
  console.log(falhas ? `\n${falhas} teste(s) falharam` : '\nTodos os testes passaram');
  process.exit(falhas ? 1 : 0);
})().catch(err => { console.error(err); process.exit(1); });
