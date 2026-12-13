// Fox.fin: a raposa analista Fox, animada.
// Desenho em partes para ganhar vida:
//  - parada: respira, pisca, abana a cauda, inclina o corpo de vez em quando e acompanha o ponteiro com os olhos;
//  - reações curtas: feliz (pulinho e orelhas em pé), pensa (inclina a cabeça), surpresa (olhos arregalados), fala (boca mexendo), chega (entra pulando).
// Tudo é decorativo (aria-hidden). Com "reduzir movimento" do sistema ou animações desligadas no jogo,
// o CSS desliga as animações e os olhos não seguem o ponteiro: a Fox fica parada e bonita.
import { s } from './ui.js';

export const CORES = { laranja: '#C9652E', laranjaClaro: '#E08A4E', marfim: '#F8F3E6', escuro: '#4A2C1F', grafite: '#1E2B2A', azul: '#2F5D8A', cobre: '#B4643A', verde: '#1F4D3F' };
const TRACO = { stroke: CORES.grafite, 'stroke-width': '1.8', 'stroke-linejoin': 'round', 'stroke-linecap': 'round' };
const OLHO = { x: 160, y: 108 }; // centro entre os olhos, para seguir o ponteiro
const vivos = new Set();

function semMovimento() {
  return document.documentElement.classList.contains('sem-movimento') || matchMedia('(prefers-reduced-motion: reduce)').matches;
}

function desenho() {
  const C = CORES;
  const pupila = s('g', { class: 'm-pupila' },
    s('ellipse', { cx: 140, cy: 108, rx: 6.2, ry: 7.4, fill: C.grafite, stroke: 'none' }),
    s('ellipse', { cx: 180, cy: 108, rx: 6.2, ry: 7.4, fill: C.grafite, stroke: 'none' }),
    s('circle', { cx: 142.4, cy: 105, r: 2.1, fill: '#fff', stroke: 'none' }),
    s('circle', { cx: 182.4, cy: 105, r: 2.1, fill: '#fff', stroke: 'none' }));
  const olho = s('g', { class: 'm-olho' }, pupila);
  const orelhaE = s('g', { class: 'm-orelha m-orelha-e' },
    s('path', { d: 'M114 82L102 26L150 62Z', fill: C.laranja }),
    s('path', { d: 'M117 72L109 38L138 61Z', fill: C.escuro, stroke: 'none' }));
  const orelhaD = s('g', { class: 'm-orelha m-orelha-d' },
    s('path', { d: 'M206 82L218 26L170 62Z', fill: C.laranja }),
    s('path', { d: 'M203 72L211 38L182 61Z', fill: C.escuro, stroke: 'none' }));
  const boca = s('g', { class: 'm-bico' },
    s('path', { class: 'm-bico-baixo', d: 'M151 152Q160 163 169 152Q160 157 151 152Z', fill: C.escuro, stroke: C.grafite, 'stroke-width': 1.4 }),
    s('path', { d: 'M160 146V152M150 151Q155 156 160 152Q165 156 170 151', fill: 'none', stroke: C.grafite, 'stroke-width': 1.6 }));
  const oculos = s('g', { class: 'm-oculos', fill: 'none', stroke: C.grafite, 'stroke-width': 2.2 },
    s('circle', { cx: 140, cy: 108, r: 13.5, fill: 'rgba(255,255,255,.18)' }),
    s('circle', { cx: 180, cy: 108, r: 13.5, fill: 'rgba(255,255,255,.18)' }),
    s('path', { d: 'M153.5 106Q160 101 166.5 106M126.5 106L112 101M193.5 106L208 101' }));
  const cabeca = s('g', { class: 'm-cabeca' },
    orelhaE, orelhaD,
    s('path', { d: 'M98 102C100 76 126 58 160 58C194 58 220 76 222 102C222 122 202 138 180 146L160 162L140 146C118 138 98 122 98 102Z', fill: C.laranja }),
    s('path', { d: 'M101 108C114 124 132 136 150 146L160 160L160 126C138 128 118 122 101 108Z', fill: C.marfim, stroke: 'none' }),
    s('path', { d: 'M219 108C206 124 188 136 170 146L160 160L160 126C182 128 202 122 219 108Z', fill: C.marfim, stroke: 'none' }),
    s('path', { d: 'M132 84q8-6 16-2M172 82q8-4 16 2', fill: 'none', stroke: C.escuro, 'stroke-width': 2.4 }),
    s('ellipse', { class: 'm-bochecha', cx: 124, cy: 128, rx: 9, ry: 5, fill: '#E5967A', stroke: 'none', opacity: 0 }),
    s('ellipse', { class: 'm-bochecha', cx: 196, cy: 128, rx: 9, ry: 5, fill: '#E5967A', stroke: 'none', opacity: 0 }),
    olho, oculos,
    s('ellipse', { cx: 160, cy: 141, rx: 8, ry: 5.6, fill: C.grafite }),
    s('ellipse', { cx: 157.5, cy: 139.4, rx: 2.4, ry: 1.4, fill: '#fff', stroke: 'none', opacity: '.7' }),
    boca);
  const corpo = s('g', { class: 'm-corpo' },
    s('path', { d: 'M112 272C100 222 108 172 140 150L180 150C212 172 220 222 208 272Z', fill: C.laranja }),
    s('path', { d: 'M138 156C150 196 152 234 160 266C168 234 170 196 182 156C168 166 152 166 138 156Z', fill: C.marfim }),
    // gravata azul de analista
    s('path', { d: 'M154 160H166L163 168L169 200L160 211L151 200L157 168Z', fill: C.azul }),
    s('path', { d: 'M136 232L132 274H148L150 234Z', fill: C.escuro }),
    s('path', { d: 'M184 234L186 274H202L198 232Z', fill: C.escuro }),
    cabeca);
  const cauda = s('g', { class: 'm-cauda' },
    s('path', { d: 'M192 270C246 284 300 266 306 222C310 192 292 172 272 176C284 198 274 230 236 240C220 244 206 246 194 248Z', fill: C.laranjaClaro }),
    s('path', { d: 'M306 222C310 192 292 172 272 176C280 186 284 200 282 214C290 214 300 216 306 222Z', fill: C.marfim }));
  const sombra = s('ellipse', { class: 'm-sombra', cx: 166, cy: 280, rx: 96, ry: 8, fill: C.grafite, opacity: '.12', stroke: 'none' });
  const fox = s('g', { class: 'm-ave' }, s('g', { class: 'm-pulo' }, s('g', TRACO, cauda, corpo)));
  return { nos: [sombra, fox], pupila };
}

// Cria a Fox. tamanho: 'grande' (abertura), 'cena' (início), 'medio' (resultado) ou 'mini' (retorno, conversa).
export function foxAnimado({ tamanho = 'medio', classe = '', chegar = false } = {}) {
  const { nos, pupila } = desenho();
  const svg = s('svg', { viewBox: '84 14 230 276', class: `fox-vivo fox-${tamanho} ${classe}`, 'aria-hidden': 'true', focusable: 'false' }, ...nos);
  if (chegar) svg.classList.add('m-chega');
  const api = {
    el: svg,
    pupila,
    reagir(estado, ms = 1300) {
      if (!svg.isConnected) return;
      svg.classList.remove('m-feliz', 'm-pensa', 'm-surpresa', 'm-chega');
      void svg.getBoundingClientRect(); // reinicia a animação se a mesma reação vier duas vezes
      svg.classList.add(`m-${estado}`);
      clearTimeout(api._t);
      api._t = setTimeout(() => svg.classList.remove(`m-${estado}`), ms);
    },
    falar(ms = 1600) {
      svg.classList.add('m-fala');
      clearTimeout(api._f);
      api._f = setTimeout(() => svg.classList.remove('m-fala'), ms);
    },
  };
  vivos.add(api);
  return api;
}

// Retrato redondo da Fox que respira e pisca (nas conversas das missões)
export function retratoVivo(classe = '') {
  const a = foxAnimado({ tamanho: 'retrato' });
  a.el.setAttribute('viewBox', '92 20 136 136');
  const el = document.createElement('span');
  el.className = `retrato retrato-vivo ${classe}`;
  el.setAttribute('aria-hidden', 'true');
  el.append(a.el);
  requestAnimationFrame(() => a.falar(1400));
  return el;
}

// Reação de todas as Fox visíveis (por exemplo, ao acertar ou errar uma etapa)
export function reagirTodos(estado) {
  for (const a of [...vivos]) {
    if (!a.el.isConnected) { vivos.delete(a); continue; }
    a.reagir(estado);
  }
}

// Os olhos acompanham o ponteiro (só com movimento permitido); um único ouvinte para todas as Fox
let quadro = 0, px = 0, py = 0;
function olhar() {
  quadro = 0;
  if (semMovimento()) return;
  for (const a of [...vivos]) {
    if (!a.el.isConnected) { vivos.delete(a); continue; }
    const r = a.el.getBoundingClientRect();
    if (!r.width) continue;
    const vb = a.el.viewBox.baseVal;
    const esc = Math.min(r.width / vb.width, r.height / vb.height);
    const ox = r.left + (r.width - vb.width * esc) / 2 + (OLHO.x - vb.x) * esc, oy = r.top + (r.height - vb.height * esc) / 2 + (OLHO.y - vb.y) * esc;
    const dx = px - ox, dy = py - oy, d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 260) * 3.2;
    a.pupila.setAttribute('transform', `translate(${(dx / d * k).toFixed(2)} ${(dy / d * k).toFixed(2)})`);
  }
}
addEventListener('pointermove', e => { px = e.clientX; py = e.clientY; if (!quadro) quadro = requestAnimationFrame(olhar); }, { passive: true });
