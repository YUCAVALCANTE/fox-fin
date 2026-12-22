// Fox.fin: as bancadas interativas das missões. Cada uma devolve { el, pronta() }:
// - pronta(): a meta da bancada foi cumprida (algumas só servem para observar e já nascem prontas);
// - ctx.aoMeta() é chamado quando a meta é cumprida pela primeira vez; ctx.aoErro(detalhe) num erro.
// Tudo funciona com teclado e leitor de tela; cada gráfico tem uma alternativa em tabela.
import { t, tx, L, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico, tabelaDados } from './ui.js';
import * as M from './logica.js';

const COR = { verde: '#1F4D3F', cobre: '#B4643A', azul: '#2F5D8A', grafite: '#1E2B2A', marfim: '#F8F3E6', linha: 'rgba(30,43,42,.22)', cobreTexto: '#8E4A26' };
const lang = () => getLang();
const R$ = (x, casas) => M.moeda(x, lang(), casas);
const P$ = (x, casas = 2) => M.pct(x, lang(), casas);
const n0 = x => M.milhar(x, 0, lang());

// Rótulo de caso fictício (o GDD pede premissas fictícias declaradas)
const seloFicticio = () => h('p', { class: 'selo-sim' }, h('span', { 'aria-hidden': 'true' }, '◇ '), L('Caso fictício: números inventados para ensinar, não recomendação de investimento.', 'Fictional case: made-up numbers for teaching, not investment advice.'));

let serial = 0;

// =====================================================================
// 1. Tabela (documento-fonte, só leitura)
// =====================================================================
function tabela(def) {
  return { el: h('div', { class: 'bancada-tabela' }, tabelaDados(def)), pronta: () => true };
}

// =====================================================================
// 2. Classificar: cada item recebe uma categoria (botões de opção nativos)
// =====================================================================
function classificar(def, ctx) {
  const id = `cl${++serial}`;
  let feita = false;
  const linhas = def.itens.map((it, i) => {
    const nome = `${id}-${i}`;
    const fb = h('p', { class: 'cl-fb', 'aria-live': 'polite' });
    const fs = h('fieldset', { class: 'cl-item' },
      h('legend', {}, rico(it.texto, 'span')),
      h('div', { class: 'cl-opcoes' }, def.categorias.map(c => h('label', { class: 'cl-op' },
        h('input', { type: 'radio', name: nome, value: c.id }), h('span', {}, tx(c.texto))))),
      fb);
    return { it, fs, fb, nome };
  });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: () => {
    let certas = 0, vazias = 0;
    linhas.forEach(({ it, fs, fb, nome }) => {
      const v = fs.querySelector(`input[name="${nome}"]:checked`)?.value;
      fs.classList.remove('certo', 'errado');
      fb.textContent = '';
      if (!v) { vazias++; return; }
      if (v === it.certa) { certas++; fs.classList.add('certo'); }
      else { fs.classList.add('errado'); fb.textContent = tx(it.fb) || L('Releia o que cada categoria quer dizer no caderno.', 'Reread what each category means in the notebook.'); }
    });
    const total = linhas.length;
    if (certas === total) {
      limpar(ret).append(h('p', { class: 'ok' }, L(`Todas as ${total} certas.`, `All ${total} correct.`)));
      if (!feita) { feita = true; ctx.aoMeta(); }
    } else {
      const msg = vazias ? L(`${certas} de ${total} certas; faltam ${vazias} sem resposta.`, `${certas} of ${total} correct; ${vazias} still unanswered.`)
        : L(`${certas} de ${total} certas. As marcadas em vermelho têm uma explicação embaixo.`, `${certas} of ${total} correct. The ones marked in red have an explanation underneath.`);
      limpar(ret).append(h('p', {}, msg));
      ctx.aoErro?.(`classificar:${certas}/${total}`);
    }
  } }, t('conferir'));
  return { el: h('div', { class: 'bancada-classificar' }, def.legenda ? rico(def.legenda, 'p', { class: 'small' }) : null, ...linhas.map(l => l.fs), h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 3. Planilha: entradas em azul (editáveis), fórmulas em preto (selecionáveis), barra de fórmulas,
//    "Mostrar fórmulas" e células de checagem. Metas: alvo (uma saída numa faixa), clicar (achar a célula),
//    checks (todas as checagens fecham, com os valores do documento).
// =====================================================================
function fmtCelula(c, v) {
  if (c.fmt === 'pct') return P$(v, Math.abs(v * 100 - Math.round(v * 100)) > 1e-9 ? 2 : 0);
  if (c.fmt === 'int') return n0(v);
  if (c.fmt === 'num') return M.milhar(v, Math.abs(v - Math.round(v)) > 1e-9 ? 2 : 0, lang());
  return R$(v);
}
const textoEntrada = (c, v) => c.fmt === 'pct' ? M.fmt(v * 100, 2, lang()) : M.milhar(v, Math.abs(v - Math.round(v)) > 1e-9 ? 2 : 0, lang());

function planilha(def, ctx) {
  const id = `pl${++serial}`;
  const celulas = def.celulas;
  const porRef = Object.fromEntries(celulas.map(c => [c.ref, c]));
  const editaveis = new Set(def.editavel === false ? [] : (def.editaveis || celulas.filter(c => !c.formula).map(c => c.ref)));
  const valores = {};
  const meta = def.meta || null;
  let feita = !meta, selecionada = null, mostrar = !!def.mostrarFormulas, res = {};

  const barraRef = h('span', { class: 'pl-ref' }, '—');
  const barraFx = h('code', { class: 'pl-fx' }, L('Selecione uma célula', 'Select a cell'));
  const barra = h('div', { class: 'pl-barra', 'aria-live': 'polite' }, h('span', { class: 'pl-fx-rot', 'aria-hidden': 'true' }, 'fx'), barraRef, barraFx);
  const toggle = h('button', { class: 'chip pl-toggle', type: 'button', 'aria-pressed': String(mostrar), onclick: () => { mostrar = !mostrar; toggle.setAttribute('aria-pressed', String(mostrar)); tabelaEl.classList.toggle('com-formulas', mostrar); } },
    L('Mostrar fórmulas', 'Show formulas'));
  const status = h('p', { class: 'pl-status', 'aria-live': 'polite' });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const metaEl = h('ul', { class: 'metas' });

  const linhas = {};
  const corpo = h('tbody');
  celulas.forEach(c => {
    const linha = c.ref.replace(/^[A-Z]+/, '');
    const rotulo = h('span', { class: 'pl-rotulo' }, tx(c.rotulo), c.unidade ? h('span', { class: 'pl-un' }, ` (${tx(c.unidade)})`) : null);
    let valorEl;
    if (!c.formula && editaveis.has(c.ref)) {
      valorEl = h('span', { class: 'pl-campo' }, c.fmt === 'moeda' ? h('span', { class: 'pl-pre', 'aria-hidden': 'true' }, 'R$') : null,
        h('input', { id: `${id}-${c.ref}`, class: 'pl-entrada', type: 'text', inputmode: 'decimal', autocomplete: 'off', value: textoEntrada(c, c.valor),
          'aria-label': `${c.ref} · ${tx(c.rotulo)}${c.unidade ? ` (${tx(c.unidade)})` : ''}`,
          oninput: e => mudar(c, e.target), onfocus: () => selecionar(c.ref, false) }),
        c.fmt === 'pct' ? h('span', { class: 'pl-suf', 'aria-hidden': 'true' }, '%') : null);
    } else {
      valorEl = h('button', { class: `pl-valor ${c.formula ? 'pl-formula' : 'pl-fixa'}${c.check ? ' pl-check' : ''}`, type: 'button', onclick: () => selecionar(c.ref, true) });
    }
    const fx = h('td', { class: 'pl-col-fx' }, h('code', {}, c.formula ? M.mostrarFormula(c.formula, lang()) : textoEntrada(c, c.valor)));
    const refBtn = h('button', { class: 'pl-refbtn', type: 'button', 'aria-label': L(`Selecionar ${c.ref}`, `Select ${c.ref}`), onclick: () => selecionar(c.ref, true) }, c.ref);
    const tr = h('tr', { class: `${c.formula ? 'tr-formula' : 'tr-entrada'}${c.check ? ' tr-check' : ''}${c.ref === def.saida ? ' tr-saida' : ''}` },
      h('th', { scope: 'row', class: 'pl-num' }, refBtn),
      h('td', { class: 'pl-col-a' }, rotulo),
      h('td', { class: 'pl-col-b' }, valorEl), fx);
    linhas[c.ref] = { tr, valorEl, c, linha };
    corpo.append(tr);
  });
  const tabelaEl = h('table', { class: `planilha${mostrar ? ' com-formulas' : ''}` },
    h('caption', { class: 'visualmente-oculto' }, tx(def.titulo) || L('Planilha', 'Spreadsheet')),
    h('thead', {}, h('tr', {}, h('th', { scope: 'col', class: 'pl-num' }, h('span', { class: 'visualmente-oculto' }, L('Célula', 'Cell'))), h('th', { scope: 'col' }, 'A'), h('th', { scope: 'col' }, 'B'), h('th', { scope: 'col', class: 'pl-col-fx' }, L('Fórmula', 'Formula')))),
    corpo);

  function selecionar(ref, anunciarSel) {
    selecionada = ref;
    const c = porRef[ref];
    Object.values(linhas).forEach(l => l.tr.classList.remove('sel', 'lida'));
    linhas[ref].tr.classList.add('sel');
    if (c.formula) M.referencias(c.formula).forEach(r => linhas[r]?.tr.classList.add('lida'));
    barraRef.textContent = ref;
    barraFx.textContent = c.formula ? M.mostrarFormula(c.formula, lang()) : `${textoEntrada(c, ref in valores ? valores[ref] : c.valor)}${c.fmt === 'pct' ? '%' : ''}  · ${L('entrada digitada', 'typed input')}`;
    if (meta?.tipo === 'clicar') confirmar.disabled = false;
    if (anunciarSel) anunciar(`${ref}: ${barraFx.textContent}`);
  }
  function mudar(c, inp) {
    const x = M.lerNumero(inp.value, lang());
    if (x == null) { inp.setAttribute('aria-invalid', 'true'); return; }
    inp.removeAttribute('aria-invalid');
    valores[c.ref] = c.fmt === 'pct' ? x / 100 : x;
    calcular(true);
  }
  function calcular(porUsuario) {
    try { res = M.calcularPlanilha(celulas, valores); } catch (e) { status.textContent = String(e.message); return; }
    Object.values(linhas).forEach(({ c, valorEl, tr }) => {
      const v = res[c.ref];
      if (valorEl.tagName === 'BUTTON') {
        valorEl.textContent = '';
        valorEl.append(fmtCelula(c, v));
        if (c.check) {
          const ok = M.checkFecha(v);
          tr.classList.toggle('fecha', ok); tr.classList.toggle('nao-fecha', !ok);
          valorEl.append(h('span', { class: 'pl-selo' }, ok ? L(' ✓ fecha', ' ✓ balances') : L(' ✕ não fecha', ' ✕ off')));
        }
      }
    });
    if (def.saida) status.textContent = `${tx(porRef[def.saida].rotulo)}: ${fmtCelula(porRef[def.saida], res[def.saida])}`;
    else {
      const ch = celulas.filter(c => c.check);
      if (ch.length) status.textContent = ch.every(c => M.checkFecha(res[c.ref])) ? L('Todas as checagens fecham.', 'All checks balance.') : L('Há checagem acesa.', 'A check is lit.');
    }
    avaliarMeta(porUsuario);
  }
  function linhaMeta(ok, texto) {
    return h('li', { class: ok ? 'ok' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '), texto, h('span', { class: 'visualmente-oculto' }, ok ? L(' (cumprida)', ' (met)') : L(' (ainda não)', ' (not yet)')));
  }
  function avaliarMeta(porUsuario) {
    if (!meta || meta.tipo === 'clicar') return;
    let ok = false;
    if (meta.tipo === 'alvo') {
      const c = porRef[meta.celula], v = res[meta.celula];
      ok = v >= meta.min - 1e-9 && v <= meta.max + 1e-9;
      const faixa = meta.max - meta.min < 2 ? fmtCelula(c, (meta.min + meta.max) / 2) : L(`entre ${fmtCelula(c, meta.min)} e ${fmtCelula(c, meta.max)}`, `between ${fmtCelula(c, meta.min)} and ${fmtCelula(c, meta.max)}`);
      limpar(metaEl).append(linhaMeta(ok, L(`Meta: ${tx(c.rotulo).toLowerCase()} ${meta.max - meta.min < 2 ? 'igual a ' : ''}${faixa}`, `Goal: ${tx(c.rotulo).toLowerCase()} ${meta.max - meta.min < 2 ? 'equal to ' : ''}${faixa}`)));
    } else if (meta.tipo === 'checks') {
      const fecham = celulas.filter(c => c.check).every(c => M.checkFecha(res[c.ref]));
      const exigidos = Object.entries(meta.valores || {}).every(([r, v]) => Math.abs((r in valores ? valores[r] : porRef[r].valor) - v) < 1e-6);
      ok = fecham && exigidos;
      limpar(metaEl).append(linhaMeta(fecham, L('Meta: todas as checagens dão zero', 'Goal: every check comes to zero')),
        fecham && !exigidos ? h('li', { class: 'aviso' }, L('A checagem zerou, mas confira com o documento: alguma entrada ficou diferente dele.', 'The check reached zero, but compare with the document: an input differs from it.')) : null);
    }
    if (ok && !feita) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
    else if (!ok && porUsuario) ctx.aoErro?.(`planilha:${meta.tipo}`);
  }

  const confirmar = h('button', { class: 'btn primario', type: 'button', disabled: true, onclick: () => {
    if (!selecionada || feita) return;
    if (selecionada === meta.certa) {
      linhas[selecionada].tr.classList.add('achada');
      limpar(ret).append(h('p', { class: 'ok' }, L(`Isso: a célula ${selecionada}.`, `Right: cell ${selecionada}.`)));
      feita = true; ctx.aoMeta();
    } else {
      limpar(ret).append(h('p', {}, h('b', {}, `${selecionada}: `), tx(meta.fbs?.[selecionada]) || L('Não é esta. Olhe a fórmula de cada célula.', 'Not this one. Look at each cell\'s formula.')));
      ctx.aoErro?.(`planilha:clicar:${selecionada}`);
    }
  } }, L('É esta célula', 'This is the cell'));

  calcular(false);
  const legenda = h('p', { class: 'pl-legenda small' }, h('span', { class: 'pl-amostra pl-amostra-entrada', 'aria-hidden': 'true' }), L(' entrada (pode digitar) ', ' input (you can type) '),
    h('span', { class: 'pl-amostra pl-amostra-formula', 'aria-hidden': 'true' }), L(' fórmula (calculada)', ' formula (calculated)'));
  const el = h('div', { class: 'bancada-planilha' },
    h('div', { class: 'pl-topo' }, barra, toggle),
    h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': tx(def.titulo) || L('Planilha', 'Spreadsheet') }, tabelaEl),
    legenda, status, meta && meta.tipo !== 'clicar' ? metaEl : null,
    meta?.tipo === 'clicar' ? h('div', { class: 'acoes esq' }, confirmar) : null, ret, seloFicticio());
  return { el, pronta: () => feita };
}

// =====================================================================
// 4. Juros simples contra compostos: taxa e prazo em controles deslizantes, barras ano a ano
// =====================================================================
function controle(rotulo, { min, max, passo, valor, sufixo, aoMudar, casas = 0 }) {
  const id = `ct${++serial}`;
  const saida = h('output', { for: id, class: 'ct-valor' });
  const mostrar = v => { saida.textContent = `${M.fmt(v, casas, lang())}${sufixo}`; };
  const inp = h('input', { id, type: 'range', min, max, step: passo, value: valor, oninput: e => { const v = Number(e.target.value); mostrar(v); inp.setAttribute('aria-valuetext', `${M.fmt(v, casas, lang())}${sufixo}`); aoMudar(v); } });
  mostrar(valor);
  inp.setAttribute('aria-valuetext', `${M.fmt(valor, casas, lang())}${sufixo}`);
  return h('div', { class: 'controle' }, h('label', { for: id }, rotulo), h('div', { class: 'ct-linha' }, inp, saida));
}

function juros(def, ctx) {
  let taxa = def.taxa, anos = def.anos;
  const P0 = def.principal, meta = def.meta;
  let feita = !meta;
  const W = 640, H = 300, X0 = 64, Y0 = 250, Y1 = 24;
  const svg = s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'grafico', role: 'img' });
  const titulo = s('title');
  svg.append(titulo);
  const g = s('g');
  svg.append(g);
  const painel = h('dl', { class: 'stats' });
  const metaEl = h('ul', { class: 'metas' });
  const alt = h('tbody');
  const desenhar = () => {
    const i = taxa / 100;
    const maxV = M.vf(P0, i, anos);
    const Y = v => Y0 - (v / maxV) * (Y0 - Y1);
    const larg = (W - X0 - 16) / (anos + 1);
    g.replaceChildren();
    [0.25, 0.5, 0.75, 1].forEach(f => {
      const v = maxV * f;
      g.append(s('line', { x1: X0, x2: W - 10, y1: Y(v), y2: Y(v), stroke: COR.linha, 'stroke-dasharray': '3 4' }),
        s('text', { x: X0 - 8, y: Y(v) + 4, 'text-anchor': 'end', class: 'g-num' }, n0(v)));
    });
    for (let a = 0; a <= anos; a++) {
      const x = X0 + a * larg;
      const vs = M.vfSimples(P0, i, a), vc = M.vf(P0, i, a);
      g.append(s('rect', { x: x + larg * 0.1, y: Y(vc), width: larg * 0.38, height: Y0 - Y(vc), fill: COR.verde, rx: 1.5 }),
        s('rect', { x: x + larg * 0.5, y: Y(vs), width: larg * 0.38, height: Y0 - Y(vs), fill: '#E9D9C8', stroke: COR.cobre, 'stroke-width': 1.2, rx: 1.5 }));
      if (anos <= 12 || a % Math.ceil(anos / 10) === 0 || a === anos) g.append(s('text', { x: x + larg / 2, y: Y0 + 16, 'text-anchor': 'middle', class: 'g-num' }, a));
    }
    if (meta) {
      const xm = X0 + meta.ano * larg + larg / 2;
      if (meta.ano <= anos) g.append(s('line', { x1: X0, x2: W - 10, y1: Y(meta.min), y2: Y(meta.min), stroke: COR.cobre, 'stroke-width': 1.5 }),
        s('text', { x: W - 12, y: Y(meta.min) - 6, 'text-anchor': 'end', class: 'g-rot' }, L(`dobro: ${R$(meta.min)}`, `double: ${R$(meta.min)}`)),
        s('circle', { cx: xm, cy: Y(M.vf(P0, i, meta.ano)), r: 5, fill: COR.cobre }));
    }
    g.append(s('line', { x1: X0, x2: W - 10, y1: Y0, y2: Y0, stroke: COR.grafite, 'stroke-width': 1.2 }),
      s('text', { x: (W + X0) / 2, y: H - 6, 'text-anchor': 'middle', class: 'g-rot' }, L('anos', 'years')));
    const vs = M.vfSimples(P0, i, anos), vc = M.vf(P0, i, anos);
    titulo.textContent = L(`Gráfico de barras: R$ ${n0(P0)} a ${taxa}% ao ano por ${anos} anos. No fim, simples ${R$(vs)} e compostos ${R$(vc)}.`, `Bar chart: R$ ${n0(P0)} at ${taxa}% a year for ${anos} years. At the end, simple ${R$(vs)} and compound ${R$(vc)}.`);
    limpar(painel).append(
      h('div', {}, h('dt', {}, L(`Simples, ano ${anos}`, `Simple, year ${anos}`)), h('dd', {}, R$(vs))),
      h('div', { class: 'destaque' }, h('dt', {}, L(`Compostos, ano ${anos}`, `Compound, year ${anos}`)), h('dd', {}, R$(vc))),
      h('div', {}, h('dt', {}, L('Composto ÷ simples', 'Compound ÷ simple')), h('dd', {}, `${M.fmt(vc / vs, 2, lang())}×`)));
    alt.replaceChildren(...Array.from({ length: anos + 1 }, (_, a) => h('tr', {}, h('th', { scope: 'row' }, a), h('td', { class: 'num' }, R$(M.vfSimples(P0, i, a), 2)), h('td', { class: 'num' }, R$(M.vf(P0, i, a), 2)))));
    if (meta) {
      const v = M.vf(P0, i, meta.ano), antes = M.vf(P0, (taxa - 1) / 100, meta.ano);
      const dobra = v >= meta.min - 1e-9, menor = antes < meta.min;
      const ok = dobra && menor;
      limpar(metaEl).append(h('li', { class: ok ? 'ok' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '),
        L(`Ano ${meta.ano} com compostos a ${taxa}%: ${R$(v)} ${dobra ? (menor ? '· dobrou, com a menor taxa inteira' : '· dobrou, mas dá com menos taxa') : '· ainda não dobrou'}`,
          `Year ${meta.ano} compounded at ${taxa}%: ${R$(v)} ${dobra ? (menor ? '· doubled, with the smallest whole rate' : '· doubled, but a lower rate works') : '· not doubled yet'}`)));
      if (ok && !feita) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
    }
  };
  const ctrls = h('div', { class: 'controles-bancada' },
    controle(L('Taxa de juros (% ao ano)', 'Interest rate (% a year)'), { min: 1, max: def.taxaMax, passo: 1, valor: taxa, sufixo: '%', aoMudar: v => { taxa = v; desenhar(); } }),
    controle(L('Prazo (anos)', 'Term (years)'), { min: 1, max: def.anosMax, passo: 1, valor: anos, sufixo: L(' anos', ' years'), aoMudar: v => { anos = v; desenhar(); } }));
  desenhar();
  const legenda = h('ul', { class: 'legenda-graf' },
    h('li', {}, h('span', { class: 'chave chave-composto', 'aria-hidden': 'true' }), L('Juros compostos (barra cheia, à esquerda)', 'Compound interest (solid bar, left)')),
    h('li', {}, h('span', { class: 'chave chave-simples', 'aria-hidden': 'true' }), L('Juros simples (barra clara com contorno, à direita)', 'Simple interest (light outlined bar, right)')));
  const el = h('div', { class: 'bancada-juros' }, ctrls, legenda, svg, painel, meta ? metaEl : null,
    h('details', { class: 'tabela-alt' }, h('summary', {}, L('Ver os valores em tabela', 'See the values as a table')),
      h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Valores ano a ano', 'Year-by-year values') },
        h('table', { class: 'tab-dados' }, h('thead', {}, h('tr', {}, [L('Ano', 'Year'), L('Simples', 'Simple'), L('Compostos', 'Compound')].map(c => h('th', { scope: 'col' }, c)))), alt))),
    seloFicticio());
  return { el, pronta: () => feita };
}

// =====================================================================
// 5. Linha do tempo de fluxos de caixa: barras nas datas, valor presente de cada fluxo e VPL conforme a taxa
// =====================================================================
function fluxo(def, ctx) {
  const F = def.fluxos;
  let taxa = def.taxa;
  const meta = def.meta;
  let feita = !meta;
  const W = 640, H = 300, X0 = 40, Ymeio = 150, A = 110;
  const maxAbs = Math.max(...F.map(Math.abs));
  const Yh = v => (Math.abs(v) / maxAbs) * A;
  const svg = s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'grafico linha-tempo', role: 'img' });
  const titulo = s('title');
  const g = s('g');
  svg.append(titulo, g);
  const painel = h('dl', { class: 'stats' });
  const metaEl = h('ul', { class: 'metas' });
  const alt = h('tbody');
  const per = tx(def.periodo) || L('período', 'period');
  const desenhar = () => {
    const i = taxa / 100;
    const larg = (W - X0 - 20) / F.length;
    g.replaceChildren(s('line', { x1: X0 - 10, x2: W - 10, y1: Ymeio, y2: Ymeio, stroke: COR.grafite, 'stroke-width': 1.4 }));
    F.forEach((c, t) => {
      const x = X0 + t * larg + larg / 2;
      const v = M.vp(c, i, t);
      const cima = c >= 0;
      // fluxo nominal (contorno) e valor presente (cheio) lado a lado
      g.append(
        s('rect', { x: x - larg * 0.34, y: cima ? Ymeio - Yh(c) : Ymeio, width: larg * 0.3, height: Yh(c), fill: 'none', stroke: cima ? COR.verde : COR.cobre, 'stroke-width': 1.6, 'stroke-dasharray': '4 3', rx: 2 }),
        s('rect', { x: x + larg * 0.04, y: cima ? Ymeio - Yh(v) : Ymeio, width: larg * 0.3, height: Yh(v), fill: cima ? COR.verde : COR.cobre, rx: 2 }),
        s('line', { x1: x, x2: x, y1: Ymeio - 4, y2: Ymeio + 4, stroke: COR.grafite }),
        s('text', { x, y: H - 8, 'text-anchor': 'middle', class: 'g-num' }, `${per} ${t}`),
        s('text', { x, y: cima ? Ymeio - Yh(c) - 8 : Ymeio + Yh(c) + 16, 'text-anchor': 'middle', class: 'g-num' }, M.milhar(c / 1000, 0, lang()) + L(' mil', 'k')));
    });
    const total = M.vpl(i, F);
    titulo.textContent = L(`Linha do tempo: ${F.length} fluxos, taxa de ${M.fmt(taxa, 2, lang())}% por ${per}. VPL ${R$(total, 0)}.`, `Timeline: ${F.length} flows, rate ${M.fmt(taxa, 2, lang())}% per ${per}. NPV ${R$(total, 0)}.`);
    const somaVP = F.slice(1).reduce((s, c, k) => s + M.vp(c, i, k + 1), 0);
    limpar(painel).append(
      h('div', {}, h('dt', {}, L('Taxa', 'Rate')), h('dd', {}, `${M.fmt(taxa, 2, lang())}%`)),
      h('div', {}, h('dt', {}, L('Entradas trazidas a hoje', 'Inflows brought to today')), h('dd', {}, R$(somaVP, 0))),
      h('div', { class: `destaque ${total >= 0 ? 'positivo' : 'negativo'}` }, h('dt', {}, L('VPL', 'NPV')), h('dd', {}, R$(total, 0))));
    alt.replaceChildren(...F.map((c, t) => h('tr', {}, h('th', { scope: 'row' }, t), h('td', { class: 'num' }, R$(c, 0)), h('td', { class: 'num' }, M.fmt(1 / (1 + i) ** t, 4, lang())), h('td', { class: 'num' }, R$(M.vp(c, i, t), 2)))));
    if (meta) {
      const ok = meta.tipo === 'zero' ? Math.abs(total) <= meta.tol : false;
      limpar(metaEl).append(h('li', { class: ok ? 'ok' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '),
        L(`VPL perto de zero (entre −${R$(meta.tol)} e +${R$(meta.tol)}): agora ${R$(total, 0)}`, `NPV close to zero (between −${R$(meta.tol)} and +${R$(meta.tol)}): now ${R$(total, 0)}`)));
      if (ok && !feita) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
    }
  };
  const ctrl = def.editavel === false ? null : h('div', { class: 'controles-bancada' },
    controle(L(`Taxa de desconto (% ao ${per})`, `Discount rate (% per ${per})`), { min: 0, max: def.taxaMax, passo: def.passo || 0.5, valor: taxa, sufixo: '%', casas: 2, aoMudar: v => { taxa = v; desenhar(); } }));
  desenhar();
  const legenda = h('ul', { class: 'legenda-graf' },
    h('li', {}, h('span', { class: 'chave chave-fluxo', 'aria-hidden': 'true' }), L('Fluxo na data em que acontece (tracejado)', 'Flow on the date it happens (dashed)')),
    h('li', {}, h('span', { class: 'chave chave-vp', 'aria-hidden': 'true' }), L('O mesmo fluxo trazido a hoje (cheio)', 'The same flow brought to today (solid)')),
    h('li', {}, L('Para cima, dinheiro que entra; para baixo, dinheiro que sai.', 'Up, money coming in; down, money going out.')));
  const el = h('div', { class: 'bancada-fluxo' }, ctrl, legenda, svg, painel, meta ? metaEl : null,
    h('details', { class: 'tabela-alt' }, h('summary', {}, L('Ver os fluxos em tabela', 'See the flows as a table')),
      h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Fluxos e valores presentes', 'Flows and present values') },
        h('table', { class: 'tab-dados' }, h('thead', {}, h('tr', {}, [per, L('Fluxo', 'Flow'), L('Fator de desconto', 'Discount factor'), L('Valor presente', 'Present value')].map(c => h('th', { scope: 'col' }, c)))), alt))),
    seloFicticio());
  return { el, pronta: () => feita };
}

// =====================================================================
// 6. Taxas: juro real contra o atalho da subtração, ou taxa anual equivalente contra "mensal × 12"
// =====================================================================
function barraPar(rotA, a, rotB, b, max) {
  const W = 560, larg = v => Math.max(2, (Math.abs(v) / (max || 1)) * (W - 220));
  const linha = (rot, v, cor, y, tracejado) => [
    s('text', { x: 0, y: y + 15, class: 'g-rot' }, rot),
    s('rect', { x: 200, y, width: larg(v), height: 22, fill: tracejado ? '#F1E3D6' : cor, stroke: cor, 'stroke-width': 1.4, 'stroke-dasharray': tracejado ? '4 3' : null, rx: 3 }),
    s('text', { x: 206 + larg(v), y: y + 16, class: 'g-num' }, `${M.fmt(v, 2, lang())}%`)];
  return s('svg', { viewBox: `0 0 ${W} 72`, class: 'grafico barras-par', 'aria-hidden': 'true' }, ...linha(rotA, a, COR.verde, 4, false), ...linha(rotB, b, COR.cobre, 42, true));
}
function taxas(def, ctx) {
  const meta = def.meta;
  let feita = !meta;
  const area = h('div', { class: 'taxas-area' });
  const painel = h('dl', { class: 'stats' });
  const metaEl = h('ul', { class: 'metas' });
  let nominal = def.nominal, inflacao = def.inflacao, mensal = def.mensal;
  const desenhar = () => {
    let exato, atalho, rotE, rotA;
    if (def.modo === 'real') {
      exato = M.real(nominal / 100, inflacao / 100) * 100; atalho = nominal - inflacao;
      rotE = L('Real exato (divisão)', 'Exact real (division)'); rotA = L('Atalho (subtração)', 'Shortcut (subtraction)');
      limpar(painel).append(
        h('div', {}, h('dt', {}, L('Fórmula', 'Formula')), h('dd', { class: 'formula-txt' }, `(1 + ${M.fmt(nominal, 1, lang())}%) ÷ (1 + ${M.fmt(inflacao, 1, lang())}%) − 1`)),
        h('div', { class: 'destaque' }, h('dt', {}, rotE), h('dd', {}, `${M.fmt(exato, 2, lang())}%`)),
        h('div', {}, h('dt', {}, rotA), h('dd', {}, `${M.fmt(atalho, 2, lang())}%`)));
    } else {
      exato = M.equivalente(mensal / 100, 12) * 100; atalho = mensal * 12;
      rotE = L('Anual equivalente (composto)', 'Equivalent annual (compound)'); rotA = L('Atalho (mensal × 12)', 'Shortcut (monthly × 12)');
      limpar(painel).append(
        h('div', {}, h('dt', {}, L('Fórmula', 'Formula')), h('dd', { class: 'formula-txt' }, `(1 + ${M.fmt(mensal, 1, lang())}%)¹² − 1`)),
        h('div', { class: 'destaque' }, h('dt', {}, rotE), h('dd', {}, `${M.fmt(exato, 2, lang())}%`)),
        h('div', {}, h('dt', {}, rotA), h('dd', {}, `${M.fmt(atalho, 2, lang())}%`)));
    }
    const gap = Math.abs(atalho - exato);
    limpar(area).append(barraPar(rotE, exato, rotA, atalho, Math.max(Math.abs(exato), Math.abs(atalho))),
      h('p', { class: 'gap', 'aria-live': 'polite' }, L(`Diferença entre o atalho e a conta certa: ${M.fmt(gap, 2, lang())} pontos percentuais.`, `Gap between the shortcut and the right calculation: ${M.fmt(gap, 2, lang())} percentage points.`)));
    if (meta) {
      const ok = gap > meta.gap;
      limpar(metaEl).append(h('li', { class: ok ? 'ok' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '),
        L(`Meta: o atalho errar por mais de ${M.fmt(meta.gap, 0, lang())} pontos (agora ${M.fmt(gap, 2, lang())})`, `Goal: the shortcut off by more than ${M.fmt(meta.gap, 0, lang())} points (now ${M.fmt(gap, 2, lang())})`)));
      if (ok && !feita) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
    }
  };
  const ctrls = def.modo === 'real'
    ? [controle(L('Juro nominal (% ao ano)', 'Nominal rate (% a year)'), { min: 0, max: def.nominalMax, passo: def.passo, valor: nominal, sufixo: '%', casas: 1, aoMudar: v => { nominal = v; desenhar(); } }),
       controle(L('Inflação (% ao ano)', 'Inflation (% a year)'), { min: 0, max: def.inflacaoMax, passo: def.passo, valor: inflacao, sufixo: '%', casas: 1, aoMudar: v => { inflacao = v; desenhar(); } })]
    : [controle(L('Taxa mensal (% ao mês)', 'Monthly rate (% a month)'), { min: 0, max: def.mensalMax, passo: def.passo, valor: mensal, sufixo: '%', casas: 1, aoMudar: v => { mensal = v; desenhar(); } })];
  desenhar();
  const el = h('div', { class: `bancada-taxas taxas-${def.modo}` }, h('div', { class: 'controles-bancada' }, ...ctrls), area, painel, meta ? metaEl : null);
  return { el, pronta: () => feita };
}

// =====================================================================
// 7. Simulação de Monte Carlo: sorteia mil cenários de demanda e mostra a distribuição do VPL
// =====================================================================
function simulacao(def, ctx) {
  const meta = def.meta;
  let feita = !meta, desvio = def.desvio;
  const W = 640, H = 260, X0 = 16, Y0 = 210, NB = 24;
  const svg = s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'grafico histograma', role: 'img' });
  const titulo = s('title');
  const g = s('g');
  svg.append(titulo, g);
  const painel = h('dl', { class: 'stats' });
  const metaEl = h('ul', { class: 'metas' });
  const alt = h('tbody');
  const desenhar = () => {
    const v = M.simularVPL({ investimento: def.investimento, fluxo: def.fluxo, anos: def.anos, taxa: def.taxa / 100, desvio: desvio / 100, n: def.n || 1000, semente: def.semente || 7 });
    const n = v.length;
    const ord = [...v].sort((a, b) => a - b);
    const media = v.reduce((a, b) => a + b, 0) / n;
    const pNeg = v.filter(x => x < 0).length / n;
    const p5 = ord[Math.floor(n * 0.05)], p95 = ord[Math.floor(n * 0.95)];
    const lim = Math.max(def.escala || 0, Math.abs(ord[0]), Math.abs(ord[n - 1]), 1);
    const larg = (W - 2 * X0) / NB;
    const bins = Array(NB).fill(0);
    v.forEach(x => { bins[Math.min(NB - 1, Math.max(0, Math.floor((x + lim) / (2 * lim) * NB)))]++; });
    const maxB = Math.max(...bins);
    g.replaceChildren();
    bins.forEach((c, k) => {
      const x = X0 + k * larg, centro = -lim + (k + 0.5) * (2 * lim / NB);
      const alt_ = c ? Math.max(2, (c / maxB) * (Y0 - 20)) : 0;
      g.append(s('rect', { x: x + 1, y: Y0 - alt_, width: larg - 2, height: alt_, fill: centro < 0 ? COR.cobre : COR.verde, rx: 1.5 }));
    });
    const xz = X0 + (W - 2 * X0) / 2;
    g.append(s('line', { x1: X0, x2: W - X0, y1: Y0, y2: Y0, stroke: COR.grafite, 'stroke-width': 1.2 }),
      s('line', { x1: xz, x2: xz, y1: 12, y2: Y0 + 6, stroke: COR.grafite, 'stroke-dasharray': '4 3' }),
      s('text', { x: xz, y: Y0 + 22, 'text-anchor': 'middle', class: 'g-num' }, L('VPL = 0', 'NPV = 0')),
      s('text', { x: X0, y: Y0 + 22, class: 'g-num' }, R$(-lim, 0)),
      s('text', { x: W - X0, y: Y0 + 22, 'text-anchor': 'end', class: 'g-num' }, R$(lim, 0)),
      s('text', { x: X0 + 4, y: 24, class: 'g-rot' }, L('VPL negativo', 'Negative NPV')),
      s('text', { x: W - X0 - 4, y: 24, 'text-anchor': 'end', class: 'g-rot' }, L('VPL positivo', 'Positive NPV')));
    titulo.textContent = L(`Histograma de ${n} cenários com desvio de demanda de ${desvio}%: VPL médio ${R$(media, 0)}, chance de VPL negativo ${P$(pNeg, 1)}.`,
      `Histogram of ${n} scenarios with ${desvio}% demand deviation: mean NPV ${R$(media, 0)}, chance of negative NPV ${P$(pNeg, 1)}.`);
    limpar(painel).append(
      h('div', {}, h('dt', {}, L('VPL médio', 'Mean NPV')), h('dd', {}, R$(media, 0))),
      h('div', { class: `destaque ${pNeg > 0.2 ? 'negativo' : 'positivo'}` }, h('dt', {}, L('Chance de VPL negativo', 'Chance of negative NPV')), h('dd', {}, P$(pNeg, 1))),
      h('div', {}, h('dt', {}, L('5% piores abaixo de', 'Worst 5% below')), h('dd', {}, R$(p5, 0))));
    alt.replaceChildren(
      h('tr', {}, h('th', { scope: 'row' }, L('Cenários sorteados', 'Scenarios drawn')), h('td', { class: 'num' }, n0(n))),
      h('tr', {}, h('th', { scope: 'row' }, L('VPL médio', 'Mean NPV')), h('td', { class: 'num' }, R$(media, 0))),
      h('tr', {}, h('th', { scope: 'row' }, L('Chance de VPL negativo', 'Chance of negative NPV')), h('td', { class: 'num' }, P$(pNeg, 1))),
      h('tr', {}, h('th', { scope: 'row' }, L('Percentil 5', '5th percentile')), h('td', { class: 'num' }, R$(p5, 0))),
      h('tr', {}, h('th', { scope: 'row' }, L('Percentil 95', '95th percentile')), h('td', { class: 'num' }, R$(p95, 0))));
    if (meta) {
      const ok = pNeg >= meta.min;
      limpar(metaEl).append(h('li', { class: ok ? 'ok' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '),
        L(`Meta: incerteza que leve a chance de VPL negativo a pelo menos ${P$(meta.min, 0)} (agora ${P$(pNeg, 1)})`, `Goal: uncertainty that takes the chance of negative NPV to at least ${P$(meta.min, 0)} (now ${P$(pNeg, 1)})`)));
      if (ok && !feita) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
    }
  };
  const ctrl = h('div', { class: 'controles-bancada' },
    controle(L('Incerteza da demanda (desvio, em %)', 'Demand uncertainty (deviation, in %)'), { min: 0, max: def.desvioMax || 40, passo: 1, valor: desvio, sufixo: '%', aoMudar: v => { desvio = v; desenhar(); } }));
  desenhar();
  const legenda = h('ul', { class: 'legenda-graf' },
    h('li', {}, h('span', { class: 'chave chave-vp', 'aria-hidden': 'true' }), L('Cenários com VPL positivo (verde)', 'Scenarios with positive NPV (green)')),
    h('li', {}, h('span', { class: 'chave chave-neg', 'aria-hidden': 'true' }), L('Cenários com VPL negativo (cobre)', 'Scenarios with negative NPV (copper)')),
    h('li', {}, L(`Cada cenário sorteia a demanda dos ${def.anos} anos; a mesma semente dá sempre o mesmo sorteio.`, `Each scenario draws demand for the ${def.anos} years; the same seed always gives the same draw.`)));
  const el = h('div', { class: 'bancada-simulacao' }, ctrl, legenda, svg, painel, meta ? metaEl : null,
    h('details', { class: 'tabela-alt' }, h('summary', {}, L('Ver o resumo em tabela', 'See the summary as a table')),
      h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Resumo da simulação', 'Simulation summary') },
        h('table', { class: 'tab-dados' }, h('thead', {}, h('tr', {}, [L('Medida', 'Measure'), L('Valor', 'Value')].map(c => h('th', { scope: 'col' }, c)))), alt))),
    seloFicticio());
  return { el, pronta: () => feita };
}

const TIPOS = { tabela, classificar, planilha, juros, fluxo, taxas, simulacao };
export const tiposBancada = Object.keys(TIPOS);

export function criarBancada(def, ctx = {}) {
  const fn = TIPOS[def.tipo];
  if (!fn) throw new Error(`bancada desconhecida: ${def.tipo}`);
  const b = fn(def, { aoMeta: () => {}, ...ctx });
  b.el.classList.add('bancada-corpo');
  return b;
}
