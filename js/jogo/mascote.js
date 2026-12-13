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

let serie = 0; // ids únicos dos degradês de cada Fox na página

function desenho() {
  const C = CORES;
  const n = `fx${++serie}`;
  const u = id => `url(#${n}-${id})`;
  const grad = (id, cores, attrs = {}) => s(attrs.r ? 'radialGradient' : 'linearGradient', { id: `${n}-${id}`, ...attrs },
    ...cores.map(([o, c, op = 1]) => s('stop', { offset: o, 'stop-color': c, 'stop-opacity': op })));
  const defs = s('defs', {},
    grad('pelo', [[0, '#E2803F'], [.55, '#CC6428'], [1, '#A84E1D']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    grad('rosto', [[0, '#F0A260', .9], [1, '#F0A260', 0]], { cx: .5, cy: .38, r: .5 }),
    grad('cauda', [[0, '#B4531F'], [.6, '#E08A4E'], [1, '#EDA066']], { x1: 0, y1: 1, x2: 1, y2: 0 }),
    grad('terno', [[0, '#2B6553'], [1, '#173D31']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    grad('lente', [[0, '#FFFFFF', .55], [.5, '#FFFFFF', .08], [1, '#FFFFFF', .25]], { x1: 0, y1: 0, x2: 1, y2: 1 }));
  const pupila = s('g', { class: 'm-pupila' },
    ...[140, 180].map(x => s('g', {},
      s('circle', { cx: x, cy: 109, r: 5.6, fill: '#8A5524', stroke: 'none' }),
      s('circle', { cx: x, cy: 109, r: 3.3, fill: C.grafite, stroke: 'none' }),
      s('circle', { cx: x + 1.8, cy: 106.8, r: 1.7, fill: '#fff', stroke: 'none' }),
      s('circle', { cx: x - 1.6, cy: 111.4, r: .8, fill: '#fff', stroke: 'none', opacity: .7 }))));
  const olho = s('g', { class: 'm-olho' },
    s('path', { d: 'M131 109Q140 99.5 149 109Q140 116.5 131 109Z', fill: '#FFFDF7', 'stroke-width': 1.2 }),
    s('path', { d: 'M171 109Q180 99.5 189 109Q180 116.5 171 109Z', fill: '#FFFDF7', 'stroke-width': 1.2 }),
    pupila,
    s('path', { d: 'M130.5 108.5Q140 98.5 149.5 108.5M170.5 108.5Q180 98.5 189.5 108.5', fill: 'none', 'stroke-width': 2 }));
  const orelha = (lado) => {
    const m = lado === 'e' ? 1 : -1, x = v => 160 - m * (160 - v);
    return s('g', { class: `m-orelha m-orelha-${lado}` },
      s('path', { d: `M${x(116)} 84C${x(108)} 66 ${x(102)} 44 ${x(103)} 24C${x(122)} 32 ${x(140)} 46 ${x(152)} 64Z`, fill: u('pelo') }),
      s('path', { d: `M${x(119)} 74C${x(113)} 62 ${x(109)} 48 ${x(109)} 36C${x(122)} 44 ${x(133)} 53 ${x(140)} 62Z`, fill: '#3B2418', stroke: 'none' }),
      s('path', { d: `M${x(118)} 70l${m * 4} -12M${x(124)} 68l${m * 3} -10M${x(130)} 66l${m * 2} -7`, fill: 'none', stroke: '#F6E3CB', 'stroke-width': 1.5 }));
  };
  const boca = s('g', { class: 'm-bico' },
    s('path', { class: 'm-bico-baixo', d: 'M152 153Q160 162 168 153Q160 157.5 152 153Z', fill: '#5A2A1E', stroke: C.grafite, 'stroke-width': 1.3 }),
    s('path', { d: 'M160 147.5V152.5M151 151.5Q155.5 156 160 152.5Q164.5 156 169 151.5', fill: 'none', stroke: C.grafite, 'stroke-width': 1.5 }));
  const oculos = s('g', { class: 'm-oculos', fill: 'none', stroke: '#3A2A20', 'stroke-width': 1.9 },
    s('rect', { x: 125.5, y: 95.5, width: 29, height: 25, rx: 11, fill: u('lente') }),
    s('rect', { x: 165.5, y: 95.5, width: 29, height: 25, rx: 11, fill: u('lente') }),
    s('path', { d: 'M154.5 104Q160 100 165.5 104M125.5 104L111 99M194.5 104L209 99' }),
    s('path', { d: 'M130 101q4-3 9-3M170 101q4-3 9-3', stroke: '#fff', 'stroke-width': 1.4, opacity: .8 }));
  const cabeca = s('g', { class: 'm-cabeca' },
    orelha('e'), orelha('d'),
    // cabeça com tufos nas bochechas
    s('path', { d: 'M160 57C195 57 217 76 220 99L231 113L222 116L228 124L214 124C204 140 184 153 160 163C136 153 116 140 106 124L92 124L98 116L89 113L100 99C103 76 125 57 160 57Z', fill: u('pelo') }),
    s('ellipse', { cx: 160, cy: 92, rx: 46, ry: 30, fill: u('rosto'), stroke: 'none' }),
    // máscara clara do focinho e das bochechas
    s('path', { d: 'M95 118C111 121 128 123 143 127C151 129 156 133 160 137C164 133 169 129 177 127C192 123 209 121 225 118L216 123C205 139 185 152 160 162C135 152 115 139 104 123Z', fill: '#FBF5EA', stroke: 'none' }),
    s('path', { d: 'M104 123C115 139 135 152 160 162C185 152 205 139 216 123', fill: 'none' }),
    // pelos da testa
    s('path', { d: 'M151 64l3 8M160 61v9M169 64l-3 8', fill: 'none', stroke: '#9C4719', 'stroke-width': 1.5, opacity: .7 }),
    // sobrancelhas
    s('path', { class: 'm-sobrancelha', d: 'M129 88q10-6 20-1M171 87q10-5 20 1', fill: 'none', stroke: '#4A2C1F', 'stroke-width': 2.6 }),
    s('ellipse', { class: 'm-bochecha', cx: 121, cy: 130, rx: 9, ry: 5, fill: '#EE9A80', stroke: 'none', opacity: 0 }),
    s('ellipse', { class: 'm-bochecha', cx: 199, cy: 130, rx: 9, ry: 5, fill: '#EE9A80', stroke: 'none', opacity: 0 }),
    olho, oculos,
    // nariz
    s('path', { d: 'M151.5 139.5Q160 134.5 168.5 139.5Q167 147.5 160 148.5Q153 147.5 151.5 139.5Z', fill: C.grafite }),
    s('ellipse', { cx: 157, cy: 139.6, rx: 2.6, ry: 1.3, fill: '#fff', stroke: 'none', opacity: .65 }),
    // pontinhos dos bigodes
    ...[[146, 146], [142, 150], [174, 146], [178, 150]].map(([cx, cy]) => s('circle', { cx, cy, r: .9, fill: '#7A5A48', stroke: 'none' })),
    boca);
  const corpo = s('g', { class: 'm-corpo' },
    // paletó verde do Instituto Meridian
    s('path', { d: 'M112 272C101 224 108 176 140 151L180 151C212 176 219 224 208 272Z', fill: u('terno') }),
    // camisa e o pelo do peito
    s('path', { d: 'M141 153L160 216L179 153C168 160 152 160 141 153Z', fill: '#FBF7EE' }),
    s('path', { d: 'M139 151Q150 166 160 167Q170 166 181 151Q171 160 160 160Q149 160 139 151Z', fill: '#FBF1E1', 'stroke-width': 1.2 }),
    // gravata azul
    s('path', { d: 'M155 163H165L162.5 171L167.5 204L160 214L152.5 204L157.5 171Z', fill: C.azul }),
    s('path', { d: 'M155.5 182l9-5M154.5 194l11-6', fill: 'none', stroke: '#5E8AB4', 'stroke-width': 1.6 }),
    // lapelas
    s('path', { d: 'M141 153L157 207L146 198L135 210C130 194 128 178 132 164Z', fill: '#163A2F' }),
    s('path', { d: 'M179 153L163 207L174 198L185 210C190 194 192 178 188 164Z', fill: '#163A2F' }),
    // lenço de bolso cobre e botão
    s('path', { d: 'M184 220l14-3.5-1.5 7.5-12.5 2Z', fill: C.cobre, 'stroke-width': 1.3 }),
    s('circle', { cx: 162.5, cy: 232, r: 2.6, fill: '#C9A55C', 'stroke-width': 1 }),
    s('path', { d: 'M160 216V270', fill: 'none', stroke: '#0F2A22', 'stroke-width': 1.3, opacity: .6 }),
    // braços e patas
    s('path', { d: 'M126 180C113 206 115 236 127 255L151 257C146 237 142 212 138 186Z', fill: '#1D4A3C' }),
    s('path', { d: 'M194 180C207 206 205 236 193 255L169 257C174 237 178 212 182 186Z', fill: '#1D4A3C' }),
    s('path', { d: 'M127 254l23 2M170 256l23 -2', fill: 'none', stroke: '#FBF7EE', 'stroke-width': 3 }),
    s('ellipse', { cx: 141, cy: 263, rx: 12.5, ry: 7.5, fill: '#B9561F' }),
    s('ellipse', { cx: 179, cy: 263, rx: 12.5, ry: 7.5, fill: '#B9561F' }),
    s('path', { d: 'M137 261v4M143 261v4M177 261v4M183 261v4', fill: 'none', stroke: '#6E3415', 'stroke-width': 1.2 }),
    cabeca);
  const cauda = s('g', { class: 'm-cauda' },
    s('path', { d: 'M192 270C246 286 302 268 308 222C312 190 292 170 270 175C283 198 274 230 236 240C220 244 206 246 194 248Z', fill: u('cauda') }),
    s('path', { d: 'M308 222C312 190 292 170 270 175C278 184 283 198 282 213C292 213 302 216 308 222Z', fill: '#FBF5EA' }),
    s('path', { d: 'M222 252q14-2 26-10M240 258q18-4 32-18M262 228q8-8 10-20', fill: 'none', stroke: '#A84E1D', 'stroke-width': 1.4, opacity: .6 }));
  const sombra = s('ellipse', { class: 'm-sombra', cx: 166, cy: 280, rx: 98, ry: 8, fill: C.grafite, opacity: '.14', stroke: 'none' });
  const fox = s('g', { class: 'm-ave' }, s('g', { class: 'm-pulo' }, s('g', TRACO, cauda, corpo)));
  return { nos: [defs, sombra, fox], pupila };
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
