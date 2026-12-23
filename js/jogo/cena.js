// Fox.fin: os cenários em miniatura. Tudo aqui é foto de uma maquete modelada em 3D (ferramentas/arte/, imagens em
// img/maquete/): o escritório da Fox, o prédio do Instituto Meridian com as 20 salas, e os móveis das telas de estudo.
// É decorativo (aria-hidden): a legenda da figura e a lista de salas dão o mesmo conteúdo em texto.
// As animações (vapor do café, luz da sala atual) param com "reduzir movimento".
import { h, s, retrato } from './ui.js';
import { L } from './i18n.js';

const MAQUETE = new URL('../../img/maquete/', import.meta.url).href;
const foto = (nome, w, alt, classe = '', extra = {}) => h('img', { src: `${MAQUETE}${nome}.webp`, width: w, height: alt, alt: '', class: classe, ...extra });
const fotoSala = (n, classe, extra) => foto(`sala-${n}`, 800, 540, classe, extra);

// Escritório: fundo, a Fox e a mesa em três camadas, para ela se mexer atrás da mesa
export function escritorio(foxSvg) {
  return h('div', { class: 'cena-escritorio', 'aria-hidden': 'true' },
    foto('escritorio', 1320, 782, 'ce-fundo'), foxSvg, foto('mesa', 1320, 782, 'ce-mesa'),
    s('svg', { class: 'ce-vapor', viewBox: '0 0 40 50', focusable: 'false' }, s('path', { d: 'M14 48q-7 -11 0 -22q7 -11 0 -22' }), s('path', { class: 'ce-vapor-2', d: 'M27 48q-7 -11 0 -22q7 -11 0 -22' })));
}

// As salas do Instituto Meridian: cada mundo é uma sala, cada ato um andar.
export const SALAS = {
  '01': ['Sala das Perguntas', 'Question Room'], '02': ['Ateliê das Planilhas', 'Spreadsheet Studio'],
  '03': ['Cofre do Tempo', 'Time Vault'], '04': ['Observatório da Economia', 'Economy Observatory'],
  '05': ['Arquivo Contábil', 'Accounting Archive'], '06': ['Balcão de Vendas', 'Sales Floor'],
  '07': ['Oficina de Custos', 'Cost Workshop'], '08': ['Almoxarifado do Caixa', 'Cash Stockroom'],
  '09': ['Galpão de Ativos', 'Asset Hall'], '10': ['Mesa de Crédito', 'Credit Desk'],
  '11': ['Sala de Integração', 'Integration Room'], '12': ['Sala de Planejamento', 'Planning Room'],
  '13': ['Canteiro de Projetos', 'Project Site'], '14': ['Mesa do Custo de Capital', 'Cost of Capital Desk'],
  '15': ['Gabinete de Valuation', 'Valuation Office'], '16': ['Sala de Cenários', 'Scenario Room'],
  '17': ['Laboratório de Risco', 'Risk Lab'], '18': ['Câmbio Global', 'Global Exchange'],
  '19': ['Sala de Auditoria', 'Audit Room'], '20': ['Auditório do Comitê', 'Committee Auditorium'],
};
export const ANDARES = [['Térreo', 'Ground floor'], ['1º andar', '1st floor'], ['2º andar', '2nd floor'], ['3º andar', '3rd floor']];
export const sala = n => L(...SALAS[n]);

// Estado de cada um dos 20 mundos: completo, atual, aberto (jogável), travado (ainda não liberado) ou breve (ainda não existe)
export function estadosMundos(C, st) {
  const jog = Object.fromEntries(C.mundos.map(m => [m.numero, m]));
  let achouAtual = false;
  const out = {};
  for (let k = 1; k <= 20; k++) {
    const n = String(k).padStart(2, '0'), m = jog[n];
    if (!m) { out[n] = { estado: 'breve', feitos: 0, total: 0 }; continue; }
    const feitos = m.missoes.filter(id => st.missoes[id]?.concluida).length;
    let estado = feitos === m.missoes.length ? 'completo' : achouAtual ? 'travado' : 'atual';
    if (estado === 'atual') achouAtual = true;
    out[n] = { estado, feitos, total: m.missoes.length };
  }
  return out;
}

// O prédio do Instituto Meridian: a fachada vazada por cima e as 20 salas encaixadas atrás, um andar por ato.
// Medidas iguais às de ferramentas/arte/predio.py. Clicar numa sala leva à sala correspondente na lista (que é o caminho acessível).
const PREDIO = { larg: 24, alt: 19, x0: 1.68, z0: 1.5, sala: 4, pe: 2.7, vx: .16, vz: .3 };
export function predio(C, st, aoEscolher) {
  const est = estadosMundos(C, st), P = PREDIO;
  const el = h('div', { class: 'predio-meridian', 'aria-hidden': 'true' });
  const pos = (e, x, y, w) => { e.style.left = `${x / P.larg * 100}%`; e.style.top = `${y / P.alt * 100}%`; if (w) e.style.width = `${w / P.larg * 100}%`; return e; };
  C.atos.forEach((a, andar) => a.mundos.forEach((n, k) => {
    const e = est[n], x = P.x0 + k * (P.sala + P.vx), y = P.alt - P.z0 - P.pe - andar * (P.pe + P.vz);
    const q = pos(h('div', { class: `pm-sala pm-${e.estado}`, 'data-mundo': n }, fotoSala(n, 'pm-foto', { loading: 'lazy' }), h('span', { class: 'pm-num' }, n)), x, y, P.sala);
    if (aoEscolher) q.addEventListener('click', () => aoEscolher(n));
    el.append(q);
    if (e.estado === 'atual') el.append(pos(h('div', { class: `pm-aqui pm-aqui-${k}` }, retrato('fox', 'pm-aqui-fox'), h('span', {}, L('Você está aqui', 'You are here'))), x + P.sala / 2, y + .25));
  }));
  el.append(foto('predio', 1536, 1216, 'pm-fachada'), h('p', { class: 'pm-placa' }, L('Instituto Meridian', 'Meridian Institute')));
  return el;
}

// A sala do mundo, em faixa: abre a lição e a missão, e ilustra o painel da sala
export function vistaSala(n, classe = '') {
  return h('div', { class: `vista-sala ${classe}`, 'aria-hidden': 'true' }, fotoSala(n, 'vista-foto'), h('span', { class: 'vista-placa' }, h('b', {}, n), ' ', sala(n)));
}

// Janela e estante dos lados da mesa nas telas de lição e missão (aparecem em telas largas)
export const paredeEsquerda = () => foto('parede-e', 480, 860, 'parede parede-e', { loading: 'lazy' });
export const paredeDireita = () => foto('parede-d', 480, 860, 'parede parede-d', { loading: 'lazy' });

// Faixa no topo do Caderno, da Revisão e do Certificado: a sala do instituto onde aquilo acontece
export function faixaSala(tipo) {
  const nome = { revisao: L('Sala de Revisão', 'Review Room'), certificado: L('Sala do Conselho', 'Board Room') }[tipo] || L('Biblioteca do Instituto', 'Institute Library');
  return h('div', { class: `faixa-sala faixa-${tipo}`, 'aria-hidden': 'true' }, foto(`faixa-${tipo}`, 1600, 236, 'faixa-foto'), foto('fox', 600, 720, 'faixa-fox'), h('span', { class: 'vista-placa' }, nome));
}
