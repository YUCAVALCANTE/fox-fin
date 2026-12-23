// Fox.fin: a raposa analista Fox, animada.
// É uma miniatura de feltro modelada em 3D (ferramentas/arte/maquete.py) e fotografada em camadas do mesmo tamanho,
// que aqui se mexem como um boneco articulado:
//  - parada: respira, pisca, abana a cauda, inclina o corpo de vez em quando e vira a cabeça para o ponteiro;
//  - reações curtas: feliz (pulinho e olhos sorrindo), pensa (inclina a cabeça), surpresa (salto), fala (balança a cabeça), chega (entra pulando).
// Tudo é decorativo (aria-hidden). Com "reduzir movimento" do sistema ou animações desligadas no jogo,
// o CSS desliga as animações e a cabeça não segue o ponteiro: a Fox fica parada e bonita.
import { s } from './ui.js';

const CAMADA = { width: 600, height: 720 };
const OLHO = { x: 253, y: 218 }; // centro entre os olhos, para seguir o ponteiro
const vivos = new Set();

function semMovimento() {
  return document.documentElement.classList.contains('sem-movimento') || matchMedia('(prefers-reduced-motion: reduce)').matches;
}

const camada = (nome, classe) => s('image', { href: new URL(`../../img/maquete/${nome}.webp`, import.meta.url).href, ...CAMADA, class: classe });

function desenho(sentada) {
  const olhar = s('g', { class: 'm-olhar' }, camada('fox-cabeca', 'm-aberto'), camada('fox-pisca', 'm-pisca'), camada('fox-feliz', 'm-sorriso'));
  const fox = s('g', { class: 'm-ave' }, s('g', { class: 'm-pulo' }, s('g', { class: 'm-cauda' }, camada('fox-cauda')),
    s('g', { class: 'm-corpo' }, camada(sentada ? 'fox-corpo-mesa' : 'fox-corpo'), s('g', { class: 'm-cabeca' }, olhar))));
  return { nos: [sentada ? null : s('ellipse', { class: 'm-sombra', cx: 262, cy: 694, rx: 150, ry: 15 }), fox], olhar };
}

// Cria a Fox. tamanho: 'grande' (abertura), 'cena' (início), 'medio' (resultado) ou 'mini' (retorno, conversa).
export function foxAnimado({ tamanho = 'medio', classe = '', chegar = false } = {}) {
  const { nos, olhar } = desenho(['cena', 'mesa'].includes(tamanho));
  const svg = s('svg', { viewBox: '0 0 600 720', class: `fox-vivo fox-${tamanho} ${classe}`, 'aria-hidden': 'true', focusable: 'false' }, ...nos);
  if (chegar) svg.classList.add('m-chega');
  const api = {
    el: svg,
    olhar,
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
  a.el.setAttribute('viewBox', '93 14 320 320');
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

// A cabeça acompanha o ponteiro (só com movimento permitido); um único ouvinte para todas as Fox
let quadro = 0, px = 0, py = 0;
function seguir() {
  quadro = 0;
  if (semMovimento()) return;
  for (const a of [...vivos]) {
    if (!a.el.isConnected) { vivos.delete(a); continue; }
    const r = a.el.getBoundingClientRect();
    if (!r.width) continue;
    const vb = a.el.viewBox.baseVal;
    const esc = Math.min(r.width / vb.width, r.height / vb.height);
    const ox = r.left + (r.width - vb.width * esc) / 2 + (OLHO.x - vb.x) * esc, oy = r.top + (r.height - vb.height * esc) / 2 + (OLHO.y - vb.y) * esc;
    const dx = px - ox, dy = py - oy, d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 260) * 7;
    a.olhar.setAttribute('transform', `translate(${(dx / d * k).toFixed(2)} ${(dy / d * k).toFixed(2)})`);
  }
}
addEventListener('pointermove', e => { px = e.clientX; py = e.clientY; if (!quadro) quadro = requestAnimationFrame(seguir); }, { passive: true });
