// Fox.fin: a cena da tela inicial. O escritório da Fox no Instituto Meridian (janela com a cidade,
// luz entrando, estante, quadro com gráfico, mesa com luminária, planilha e café) e, embaixo,
// o mapa da jornada com os mundos jogáveis: concluído, atual ("você está aqui") e travado.
// Tudo é decorativo (aria-hidden): a legenda da figura e a lista de mundos dão o mesmo conteúdo em texto.
// As animações (vapor do café, janelas acendendo, folhas, anel do "você está aqui") param com "reduzir movimento".
import { s } from './ui.js';
import { L } from './i18n.js';

const GLIFOS = new URL('../../img/glifos.svg', import.meta.url).href;
const TR = { stroke: '#1E2B2A', 'stroke-width': 1.6, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' };

function degrade(id, cores, attrs = {}) {
  return s(attrs.r ? 'radialGradient' : 'linearGradient', { id, ...attrs },
    ...cores.map(([o, c, op = 1]) => s('stop', { offset: o, 'stop-color': c, 'stop-opacity': op })));
}

// Escritório com a Fox (o svg da Fox entra entre o fundo e a mesa, então a mesa fica na frente dela)
export function escritorio(foxSvg) {
  const svg = s('svg', { viewBox: '0 -80 640 380', class: 'cena-escritorio', 'aria-hidden': 'true', focusable: 'false' });
  svg.append(s('defs', {},
    degrade('ce-parede', [[0, '#FCF8EE'], [1, '#F1E7D3']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('ce-ceu', [[0, '#D7E6E3'], [.6, '#F3E2C6'], [1, '#F6CFA4']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('ce-luz', [[0, '#FFF3D2', .75], [1, '#FFF3D2', 0]], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('ce-madeira', [[0, '#9B6842'], [1, '#7A4C2E']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('ce-frente', [[0, '#6E4429'], [1, '#5A3721']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('ce-abajur', [[0, '#FFE6A8', .7], [1, '#FFE6A8', 0]], { cx: .5, cy: .2, r: .6 }),
    degrade('ce-sol', [[0, '#FBE3B5'], [1, '#F2B46E']], { cx: .5, cy: .5, r: .5 }),
    s('clipPath', { id: 'ce-janela' }, s('rect', { x: 34, y: 30, width: 212, height: 172, rx: 6 }))));

  // parede, rodapé e piso
  svg.append(
    s('rect', { y: -80, width: 640, height: 380, fill: 'url(#ce-parede)' }),
    // teto com moldura e um pendente aceso
    s('rect', { y: -80, width: 640, height: 22, fill: '#EFE4CD' }),
    s('path', { d: 'M0 -58H640M0 -52H640', stroke: '#CDBFA4', 'stroke-width': 2 }),
    s('path', { d: 'M540 -58V-24', stroke: '#1E2B2A', 'stroke-width': 1.4 }),
    s('path', { d: 'M524 -10Q524 -26 540 -26Q556 -26 556 -10Z', fill: '#1F4D3F', ...TR }),
    s('ellipse', { cx: 540, cy: -8, rx: 9, ry: 3, fill: '#FFE6A8' }),
    s('path', { d: 'M531 -8L480 70H600L549 -8Z', fill: 'url(#ce-luz)', opacity: .5 }),
    // placa do instituto na parede
    s('rect', { x: 272, y: -40, width: 156, height: 30, rx: 4, fill: '#1F4D3F', ...TR }),
    s('rect', { x: 276, y: -36, width: 148, height: 22, rx: 2, fill: 'none', stroke: '#C9A55C', 'stroke-width': 1 }),
    s('text', { x: 350, y: -20, 'text-anchor': 'middle', class: 'ce-placa' }, L('INSTITUTO MERIDIAN', 'MERIDIAN INSTITUTE')),
    s('rect', { y: 226, width: 640, height: 74, fill: '#E9DFCB' }),
    s('path', { d: 'M0 226H640', stroke: '#CDBFA4', 'stroke-width': 2 }),
    s('path', { d: 'M0 236H640', stroke: '#D9CDB5', 'stroke-width': 1 }));

  // janela com a cidade ao amanhecer
  const cidade = s('g', { 'clip-path': 'url(#ce-janela)' },
    s('rect', { x: 34, y: 30, width: 212, height: 172, fill: 'url(#ce-ceu)' }),
    s('circle', { cx: 196, cy: 138, r: 22, fill: 'url(#ce-sol)', opacity: .9 }),
    s('path', { class: 'ce-nuvem', d: 'M60 70q8-12 22-6q10-10 22 0q12-2 12 8H58q-4-2 2-2Z', fill: '#FFFFFF', opacity: .7 }),
    s('path', { class: 'ce-nuvem ce-nuvem-2', d: 'M150 56q6-9 16-4q8-8 17 0q9-1 9 6H148q-3-2 2-2Z', fill: '#FFFFFF', opacity: .55 }),
    // prédios ao longe
    ...[[34, 128, 26], [62, 110, 20], [84, 140, 24], [110, 118, 18], [130, 96, 26], [158, 132, 22], [182, 112, 18], [202, 124, 26], [228, 104, 20]]
      .map(([x, y, w]) => s('rect', { x, y, width: w, height: 210 - y, fill: '#B9CBC5' })),
    // prédios na frente, com janelas
    ...[[40, 150, 34], [80, 132, 30], [116, 160, 26], [146, 122, 36], [188, 148, 30], [222, 138, 28]].flatMap(([x, y, w], k) => {
      const g = [s('rect', { x, y, width: w, height: 210 - y, fill: '#7F9C93' })];
      for (let yy = y + 8; yy < 196; yy += 11) for (let xx = x + 5; xx < x + w - 5; xx += 9) {
        const acesa = (xx * 7 + yy * 3 + k) % 5 === 0;
        g.push(s('rect', { x: xx, y: yy, width: 4, height: 5, fill: acesa ? '#F8DFA4' : '#A9BEB7', class: acesa ? `ce-acesa ce-acesa-${(xx + yy) % 3}` : null }));
      }
      return g;
    }),
    // o Instituto Meridian: a torre com cúpula verde
    s('rect', { x: 108, y: 84, width: 24, height: 126, fill: '#5E7E74' }),
    s('path', { d: 'M106 86Q120 66 134 86Z', fill: '#1F4D3F' }),
    s('path', { d: 'M120 68V58', stroke: '#1F4D3F', 'stroke-width': 1.6 }),
    s('path', { d: 'M120 58l8 3-8 3Z', fill: '#B4643A' }));
  svg.append(cidade,
    s('rect', { x: 34, y: 30, width: 212, height: 172, rx: 6, fill: 'none', stroke: '#1F4D3F', 'stroke-width': 6 }),
    s('path', { d: 'M140 30V202M34 116H246', stroke: '#1F4D3F', 'stroke-width': 4 }),
    s('rect', { x: 26, y: 200, width: 228, height: 9, rx: 2, fill: '#F7F0E2', ...TR }),
    // luz da janela no chão e na parede
    s('path', { d: 'M38 209H244L360 300H96Z', fill: 'url(#ce-luz)', opacity: .8 }));

  // estante com livros e uma planta
  const livros = [];
  [[60, '#1F4D3F', '#2F5D8A', '#B4643A', '#E8D9B8', '#1F4D3F', '#8E4A26'], [112, '#2F5D8A', '#E8D9B8', '#B4643A', '#1F4D3F', '#C9A55C'], [164, '#8E4A26', '#1F4D3F', '#E8D9B8', '#2F5D8A', '#B4643A', '#1F4D3F']].forEach(([base, ...cores]) => {
    let x = 474;
    cores.forEach((c, k) => {
      const w = 10 + ((k * 5) % 7), hh = 34 + ((k * 7) % 10);
      livros.push(s('rect', { x, y: base - hh, width: w, height: hh, rx: 1.5, fill: c, ...TR, 'stroke-width': 1.2 }));
      x += w + 1;
    });
    livros.push(s('path', { d: `M${x + 2} ${base}l14 -30`, stroke: '#1E2B2A', 'stroke-width': 1.2 }), s('rect', { x: x + 4, y: base - 40, width: 9, height: 40, rx: 1.5, fill: '#E8D9B8', transform: `rotate(24 ${x + 8} ${base})`, ...TR, 'stroke-width': 1.2 }));
  });
  svg.append(s('g', {},
    s('rect', { x: 466, y: 14, width: 150, height: 212, fill: '#EADBC0', ...TR }),
    ...[60, 112, 164, 216].map(y => s('rect', { x: 466, y, width: 150, height: 6, fill: '#B98B5E', ...TR, 'stroke-width': 1.2 })),
    ...livros,
    s('g', { class: 'ce-folhas' },
      s('path', { d: 'M584 26q-14 -12 -6 -24q8 10 6 24ZM588 26q4 -18 18 -20q-4 14 -18 20ZM586 26q-2 -14 -14 -14q2 10 14 14Z', fill: '#5E8C6A', ...TR, 'stroke-width': 1.2 })),
    s('path', { d: 'M576 26h22l-3 30h-16Z', fill: '#B4643A', ...TR, 'stroke-width': 1.2 }),
    // relógio
    s('circle', { cx: 512, cy: 192, r: 13, fill: '#FFFCF4', ...TR }),
    s('path', { d: 'M512 184v8l6 3', fill: 'none', stroke: '#1E2B2A', 'stroke-width': 1.6 }),
    s('rect', { x: 540, y: 180, width: 46, height: 30, rx: 2, fill: '#2F5D8A', ...TR, 'stroke-width': 1.2 }),
    s('rect', { x: 546, y: 172, width: 40, height: 8, rx: 1.5, fill: '#E8D9B8', ...TR, 'stroke-width': 1.2 })));

  // planta grande no canto
  svg.append(s('g', {},
    s('g', { class: 'ce-folhas ce-folhas-2' },
      s('path', { d: 'M38 250C14 230 12 196 24 180C34 200 40 224 40 250Z', fill: '#4E7E5C', ...TR }),
      s('path', { d: 'M44 250C46 220 60 196 82 190C76 214 64 236 44 250Z', fill: '#6B9A74', ...TR }),
      s('path', { d: 'M42 250C36 222 40 200 52 186C58 206 52 232 42 250Z', fill: '#5E8C6A', ...TR })),
    s('path', { d: 'M22 248h42l-6 46H28Z', fill: '#F7F0E2', ...TR }),
    s('path', { d: 'M24 260h38', stroke: '#B4643A', 'stroke-width': 3 })));

  // a Fox
  foxSvg.setAttribute('x', 236); foxSvg.setAttribute('y', 30);
  foxSvg.setAttribute('width', 198); foxSvg.setAttribute('height', 236);
  svg.append(foxSvg);

  // mesa (na frente da Fox)
  svg.append(s('g', {},
    s('ellipse', { cx: 196, cy: 240, rx: 70, ry: 16, fill: 'url(#ce-abajur)' }),
    s('rect', { x: 140, y: 252, width: 400, height: 52, fill: 'url(#ce-frente)', ...TR }),
    s('rect', { x: 200, y: 262, width: 90, height: 26, rx: 2, fill: 'none', stroke: '#3E2516', 'stroke-width': 1.4 }),
    s('rect', { x: 390, y: 262, width: 90, height: 26, rx: 2, fill: 'none', stroke: '#3E2516', 'stroke-width': 1.4 }),
    s('path', { d: 'M236 275h18M426 275h18', stroke: '#C9A55C', 'stroke-width': 3, 'stroke-linecap': 'round' }),
    s('rect', { x: 120, y: 238, width: 440, height: 16, rx: 3, fill: 'url(#ce-madeira)', ...TR }),
    s('path', { d: 'M126 242H554', stroke: '#B88457', 'stroke-width': 1.4, opacity: .8 }),
    // luminária
    s('ellipse', { cx: 178, cy: 238, rx: 18, ry: 4, fill: '#1F4D3F', ...TR }),
    s('path', { d: 'M178 236L166 196L198 174', fill: 'none', stroke: '#1E2B2A', 'stroke-width': 3.2 }),
    s('path', { d: 'M178 236L166 196L198 174', fill: 'none', stroke: '#2B6553', 'stroke-width': 1.6 }),
    s('circle', { cx: 166, cy: 196, r: 3, fill: '#C9A55C', ...TR, 'stroke-width': 1.2 }),
    s('path', { d: 'M188 168L216 158L226 190L200 196Z', fill: '#B4643A', ...TR }),
    s('path', { d: 'M201 195L226 189', stroke: '#FFE6A8', 'stroke-width': 2.4 }),
    // planilha na mesa (em perspectiva) e caneta
    s('path', { d: 'M282 236L292 226H392L400 236Z', fill: '#FFFCF4', ...TR, 'stroke-width': 1.2 }),
    s('path', { d: 'M290 233H394M296 229H390M318 226L314 236M346 226L346 236M372 226L376 236', stroke: '#B9CCC2', 'stroke-width': .9 }),
    s('path', { d: 'M300 231h10', stroke: '#2F5D8A', 'stroke-width': 1.6 }),
    s('path', { d: 'M404 234l30 -6', stroke: '#1E2B2A', 'stroke-width': 3.4, 'stroke-linecap': 'round' }),
    s('path', { d: 'M406 233.6l26 -5.2', stroke: '#C9A55C', 'stroke-width': 1.4, 'stroke-linecap': 'round' }),
    // xícara de café com vapor
    s('g', { class: 'ce-vapor' },
      s('path', { d: 'M466 204q-6 -8 0 -16q6 -8 0 -16', fill: 'none', stroke: '#B8AFA0', 'stroke-width': 2, 'stroke-linecap': 'round' }),
      s('path', { class: 'ce-vapor-2', d: 'M478 206q-6 -8 0 -16q6 -8 0 -16', fill: 'none', stroke: '#B8AFA0', 'stroke-width': 2, 'stroke-linecap': 'round' })),
    s('path', { d: 'M486 218q12 0 12 9q0 8-12 8', fill: 'none', stroke: '#1E2B2A', 'stroke-width': 4 }),
    s('path', { d: 'M486 218q12 0 12 9q0 8-12 8', fill: 'none', stroke: '#2F5D8A', 'stroke-width': 2 }),
    s('path', { d: 'M456 212h32l-3 24q-1 3-4 3h-18q-3 0-4-3Z', fill: '#2F5D8A', ...TR }),
    s('path', { d: 'M457.5 220h29', stroke: '#B4643A', 'stroke-width': 3 }),
    s('ellipse', { cx: 472, cy: 212, rx: 16, ry: 3, fill: '#5A3721', ...TR, 'stroke-width': 1.2 }),
    // pasta de relatórios
    s('rect', { x: 504, y: 226, width: 46, height: 12, rx: 2, fill: '#E8D9B8', ...TR, 'stroke-width': 1.2 }),
    s('rect', { x: 508, y: 218, width: 40, height: 9, rx: 2, fill: '#1F4D3F', ...TR, 'stroke-width': 1.2 }),
    s('path', { d: 'M516 222.5h14', stroke: '#C9A55C', 'stroke-width': 1.4 })));
  return svg;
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

// O prédio do Instituto Meridian em corte: 4 andares (atos) de 5 salas (mundos), cúpula no alto.
// Decorativo; clicar numa sala leva à sala correspondente na lista (que é o caminho acessível).
export function predio(C, st, aoEscolher) {
  const est = estadosMundos(C, st);
  const svg = s('svg', { viewBox: '0 -60 900 660', class: 'predio-meridian', 'aria-hidden': 'true', focusable: 'false' });
  svg.append(s('defs', {},
    degrade('pm-ceu', [[0, '#173D31'], [1, '#2B6553']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('pm-luz', [[0, '#FFF1CC'], [1, '#F6DDB0']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('pm-luz-atual', [[0, '#FFF6DC'], [1, '#FBE3B0']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('pm-escuro', [[0, '#4A5C57'], [1, '#3A4A46']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('pm-obra', [[0, '#F6E3BC'], [1, '#E9CF9E']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('pm-cone', [[0, '#FFE9B0', .75], [1, '#FFE9B0', 0]], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    degrade('pm-pedra', [[0, '#F4ECDB'], [1, '#E3D6BC']], { x1: 0, y1: 0, x2: 0, y2: 1 })));
  // céu noturno-verde com estrelas, para as salas acesas brilharem
  svg.append(s('rect', { y: -60, width: 900, height: 660, fill: 'url(#pm-ceu)' }),
    ...[[60, 40], [140, 90], [230, 30], [700, 50], [780, 110], [840, 40], [610, 24], [300, 70], [520, 60]].map(([x, y], k) => s('circle', { cx: x, cy: y, r: k % 3 ? 1.4 : 2, fill: '#F8F3E6', class: `pm-estrela pm-estrela-${k % 3}` })),
    s('circle', { cx: 790, cy: 70, r: 18, fill: '#F8E7C2', opacity: .9 }), s('circle', { cx: 798, cy: 64, r: 16, fill: '#1F4D3F' }));
  const X0 = 90, LARG = 144, Y0 = 520, ALT = 96; // térreo começa em Y0 e sobe
  // corpo do prédio
  svg.append(
    s('path', { d: `M${X0 - 40} ${Y0 + 34}H${X0 + LARG * 5 + 40}V${Y0 + 50}H${X0 - 40}Z`, fill: '#D8CAAD', ...TR }),
    s('path', { d: `M${X0 - 26} ${Y0 + 18}H${X0 + LARG * 5 + 26}V${Y0 + 34}H${X0 - 26}Z`, fill: '#E8DCC3', ...TR }),
    s('rect', { x: X0 - 18, y: Y0 - ALT * 4 - 18, width: LARG * 5 + 36, height: ALT * 4 + 36, fill: 'url(#pm-pedra)', ...TR, 'stroke-width': 2 }),
    // frontão e cúpula
    s('path', { d: `M${X0 - 30} ${Y0 - ALT * 4 - 18}L450 ${Y0 - ALT * 4 - 70}L${X0 + LARG * 5 + 30} ${Y0 - ALT * 4 - 18}Z`, fill: '#EFE4CD', ...TR, 'stroke-width': 2 }),
    s('path', { d: `M370 ${Y0 - ALT * 4 - 56}Q450 ${Y0 - ALT * 4 - 170} 530 ${Y0 - ALT * 4 - 56}Z`, fill: '#2B6553', ...TR, 'stroke-width': 2 }),
    s('path', { d: `M410 ${Y0 - ALT * 4 - 60}Q450 ${Y0 - ALT * 4 - 150} 490 ${Y0 - ALT * 4 - 60}M450 ${Y0 - ALT * 4 - 113}V${Y0 - ALT * 4 - 60}`, fill: 'none', stroke: '#173D31', 'stroke-width': 1.6 }),
    s('path', { d: `M450 ${Y0 - ALT * 4 - 113}V${Y0 - ALT * 4 - 140}`, stroke: '#1E2B2A', 'stroke-width': 2 }),
    s('path', { class: 'pm-bandeira', d: `M450 ${Y0 - ALT * 4 - 140}l22 6-22 7Z`, fill: '#B4643A', ...TR, 'stroke-width': 1.2 }),
    s('text', { x: 450, y: Y0 - ALT * 4 - 28, 'text-anchor': 'middle', class: 'pm-placa' }, L('INSTITUTO MERIDIAN', 'MERIDIAN INSTITUTE')));
  const salas = [];
  C.atos.forEach((a, andar) => {
    const y = Y0 - ALT * (andar + 1);
    a.mundos.forEach((n, k) => {
      const x = X0 + LARG * k, e = est[n];
      const aceso = e.estado !== 'travado' && e.estado !== 'breve';
      const g = s('g', { class: `pm-sala pm-${e.estado}`, 'data-mundo': n, transform: `translate(${x} ${y})` });
      g.append(s('rect', { width: LARG, height: ALT, fill: e.estado === 'atual' ? 'url(#pm-luz-atual)' : aceso ? 'url(#pm-luz)' : e.estado === 'breve' ? 'url(#pm-obra)' : 'url(#pm-escuro)' }),
        s('rect', { y: ALT - 12, width: LARG, height: 12, fill: aceso ? '#C99B6B' : e.estado === 'breve' ? '#A88C66' : '#2E3B38' }));
      if (aceso) {
        g.append(
          s('path', { d: `M${LARG / 2} 0V14`, stroke: '#1E2B2A', 'stroke-width': 1.2 }),
          s('path', { d: `M${LARG / 2 - 9} 22L${LARG / 2 - 5} 14H${LARG / 2 + 5}L${LARG / 2 + 9} 22Z`, fill: '#B4643A', ...TR, 'stroke-width': 1.2 }),
          s('path', { d: `M${LARG / 2 - 9} 22L${LARG / 2 - 40} ${ALT - 12}H${LARG / 2 + 40}L${LARG / 2 + 9} 22Z`, fill: 'url(#pm-cone)' }),
          // quadro com o símbolo do mundo
          s('rect', { x: 14, y: 22, width: 34, height: 34, rx: 3, fill: '#FFFCF4', stroke: '#1F4D3F', 'stroke-width': 2.4 }),
          s('use', { href: `${GLIFOS}#g${n}`, x: 18, y: 26, width: 26, height: 26, class: 'pm-glifo' }),
          // estante e mesa
          s('rect', { x: LARG - 38, y: 24, width: 26, height: 60, fill: '#E2CDA6', ...TR, 'stroke-width': 1.2 }),
          ...[38, 52, 66].map(yy => s('path', { d: `M${LARG - 38} ${yy}h26`, stroke: '#1E2B2A', 'stroke-width': 1.2 })),
          ...[[LARG - 35, 28, '#1F4D3F'], [LARG - 29, 30, '#2F5D8A'], [LARG - 24, 27, '#B4643A'], [LARG - 34, 56, '#B4643A'], [LARG - 27, 57, '#1F4D3F']].map(([xx, yy, c]) => s('rect', { x: xx, y: yy, width: 4.5, height: 10, fill: c })),
          s('rect', { x: 36, y: ALT - 30, width: 66, height: 6, rx: 1.5, fill: '#8A5A3A', ...TR, 'stroke-width': 1.2 }),
          s('path', { d: `M42 ${ALT - 24}V${ALT - 12}M96 ${ALT - 24}V${ALT - 12}`, stroke: '#1E2B2A', 'stroke-width': 1.6 }),
          s('rect', { x: 52, y: ALT - 40, width: 22, height: 10, rx: 1, fill: '#FFFCF4', ...TR, 'stroke-width': 1 }));
      } else if (e.estado === 'travado') {
        // sala com a luz apagada e a porta trancada: os móveis aparecem na penumbra
        g.append(
          s('rect', { x: 14, y: 22, width: 34, height: 34, rx: 3, fill: '#5E716B', stroke: '#2E3B38', 'stroke-width': 2 }),
          s('use', { href: `${GLIFOS}#g${n}`, x: 18, y: 26, width: 26, height: 26, class: 'pm-glifo-apagado' }),
          s('rect', { x: LARG - 38, y: 24, width: 26, height: 60, fill: '#53645F', stroke: '#2E3B38', 'stroke-width': 1.2 }),
          s('rect', { x: LARG / 2 - 18, y: ALT - 64, width: 36, height: 52, rx: 2, fill: '#7A4C2E', ...TR, 'stroke-width': 1.4 }),
          s('rect', { x: LARG / 2 - 12, y: ALT - 58, width: 24, height: 18, rx: 1, fill: 'none', stroke: '#9B6842', 'stroke-width': 1.2 }),
          s('circle', { cx: LARG / 2 + 11, cy: ALT - 36, r: 2, fill: '#C9A55C' }));
      } else {
        // sala que abre numa próxima versão: luz baixa e cortinas fechadas
        const cor = ['#2B6553', '#2F5D8A', '#B4643A', '#8E4A26'][andar], dobra = ['#1F4D3F', '#244A70', '#8E4A26', '#6E3A1E'][andar];
        g.append(
          s('rect', { x: 6, y: 6, width: LARG - 12, height: 6, rx: 2, fill: '#8A6A44' }),
          s('path', { d: `M8 12H${LARG / 2 - 2}C${LARG / 2 - 6} 40 ${LARG / 2 - 10} 64 ${LARG / 2 - 4} ${ALT - 12}H8Z`, fill: cor, opacity: .92 }),
          s('path', { d: `M${LARG - 8} 12H${LARG / 2 + 2}C${LARG / 2 + 6} 40 ${LARG / 2 + 10} 64 ${LARG / 2 + 4} ${ALT - 12}H${LARG - 8}Z`, fill: cor, opacity: .92 }),
          s('path', { d: `M24 12V${ALT - 12}M40 12V${ALT - 12}M${LARG - 24} 12V${ALT - 12}M${LARG - 40} 12V${ALT - 12}`, stroke: dobra, 'stroke-width': 2, opacity: .55 }),
          s('path', { d: `M8 ${ALT / 2 + 6}q14 6 26 0M${LARG - 8} ${ALT / 2 + 6}q-14 6 -26 0`, stroke: '#C9A55C', 'stroke-width': 2.4, fill: 'none' }));
      }
      // placa da sala
      g.append(s('rect', { x: LARG / 2 - 34, y: 4, width: 24, height: 14, rx: 7, fill: aceso ? '#FFFCF4' : '#1E2A27', opacity: .92 }), s('text', { x: LARG / 2 - 22, y: 14.5, 'text-anchor': 'middle', class: aceso ? 'pm-num' : 'pm-num pm-num-apagado' }, n));
      if (e.estado === 'completo') g.append(s('g', { transform: `translate(${LARG - 16} 12)` }, s('circle', { r: 8, fill: '#1F4D3F' }), s('path', { d: 'M-3.5 0l2.5 2.5 4.5-5', fill: 'none', stroke: '#F8F3E6', 'stroke-width': 1.8, 'stroke-linecap': 'round' })));
      if (e.estado === 'travado') g.append(s('g', { transform: `translate(${LARG - 16} 12)` }, s('rect', { x: -4, y: -1, width: 8, height: 6.5, rx: 1, fill: '#C9A55C' }), s('path', { d: 'M-2.4 -1v-2.4a2.4 2.4 0 0 1 4.8 0V-1', fill: 'none', stroke: '#C9A55C', 'stroke-width': 1.4 })));
      if (e.estado === 'atual') {
        g.append(s('rect', { class: 'pm-contorno', x: 2, y: 2, width: LARG - 4, height: ALT - 4, rx: 3 }));
      }
      // divisória
      g.append(s('path', { d: `M${LARG} 0V${ALT}`, stroke: '#1E2B2A', 'stroke-width': 1.4 }));
      if (aoEscolher) g.addEventListener('click', () => aoEscolher(n));
      salas.push(g);
    });
  });
  svg.append(...salas);
  // lajes entre os andares e colunas na fachada
  for (let k = 0; k <= 4; k++) svg.append(s('rect', { x: X0 - 18, y: Y0 - ALT * k - (k ? 4 : 0), width: LARG * 5 + 36, height: k ? 8 : 6, fill: '#E8DCC3', ...TR, 'stroke-width': 1.4 }));
  svg.append(...[X0 - 18, X0 + LARG * 5].map(x => s('rect', { x, y: Y0 - ALT * 4, width: 18, height: ALT * 4, fill: '#F1E7D3', ...TR, 'stroke-width': 1.4 })));
  // rótulos dos andares
  C.atos.forEach((a, andar) => svg.append(s('text', { x: X0 - 52, y: Y0 - ALT * andar - ALT / 2, class: 'pm-andar', 'text-anchor': 'middle', transform: `rotate(-90 ${X0 - 52} ${Y0 - ALT * andar - ALT / 2})` }, L(...ANDARES[andar]).toUpperCase())));
  // a Fox na sala atual (cabeça espiando atrás da mesa)
  const atual = Object.entries(est).find(([, e]) => e.estado === 'atual');
  if (atual) {
    const andar = C.atos.findIndex(a => a.mundos.includes(atual[0])), k = C.atos[andar].mundos.indexOf(atual[0]);
    const x = X0 + LARG * k, y = Y0 - ALT * (andar + 1);
    svg.append(s('use', { href: '#raposa-fox', x: x + 50, y: y + 18, width: 48, height: 58, class: 'pm-fox' }),
      s('g', { transform: `translate(${x + LARG / 2} ${y - 6})` }, s('g', { class: 'pm-aqui' },
        s('rect', { x: -58, y: -24, width: 116, height: 22, rx: 11, fill: '#B4643A', ...TR, 'stroke-width': 1.2 }),
        s('path', { d: 'M-6 -2L0 6L6 -2Z', fill: '#B4643A' }),
        s('text', { y: -9, 'text-anchor': 'middle', class: 'pm-aqui-txt' }, L('Você está aqui', 'You are here')))));
  }
  return svg;
}

// Paredes da sala nas telas de lição e missão (decorativas; aparecem dos lados em telas largas)
export function paredeEsquerda() {
  const svg = s('svg', { viewBox: '0 0 260 520', class: 'parede parede-e', focusable: 'false' });
  svg.append(s('defs', {},
    degrade('pe-ceu', [[0, '#D7E6E3'], [.6, '#F3E2C6'], [1, '#F6CFA4']], { x1: 0, y1: 0, x2: 0, y2: 1 }),
    s('clipPath', { id: 'pe-jan' }, s('rect', { x: 40, y: 50, width: 180, height: 250, rx: 90 }))));
  svg.append(
    s('g', { 'clip-path': 'url(#pe-jan)' },
      s('rect', { x: 40, y: 50, width: 180, height: 250, fill: 'url(#pe-ceu)' }),
      s('circle', { cx: 170, cy: 210, r: 20, fill: '#F2B46E', opacity: .85 }),
      ...[[40, 200, 30], [70, 170, 26], [96, 120, 24], [120, 190, 30], [150, 160, 26], [176, 205, 44]].map(([x, y, w]) => s('rect', { x, y, width: w, height: 300 - y, fill: '#9DB5AD' })),
      s('rect', { x: 100, y: 110, width: 18, height: 190, fill: '#5E7E74' }), s('path', { d: 'M98 112Q109 94 120 112Z', fill: '#1F4D3F' }),
      ...[[46, 214], [56, 238], [76, 186], [128, 206], [158, 176], [184, 222], [200, 246], [134, 250]].map(([x, y]) => s('rect', { x, y, width: 5, height: 6, fill: '#F8DFA4' }))),
    s('rect', { x: 40, y: 50, width: 180, height: 250, rx: 90, fill: 'none', stroke: '#1F4D3F', 'stroke-width': 7 }),
    s('path', { d: 'M130 50V300M40 180H220', stroke: '#1F4D3F', 'stroke-width': 4 }),
    s('rect', { x: 30, y: 298, width: 200, height: 10, rx: 2, fill: '#F7F0E2', ...TR }),
    // cortinas presas
    s('path', { d: 'M22 34C40 120 40 220 28 320L52 318C58 240 54 140 40 34Z', fill: '#B4643A', ...TR }),
    s('path', { d: 'M238 34C220 120 220 220 232 320L208 318C202 240 206 140 220 34Z', fill: '#B4643A', ...TR }),
    s('rect', { x: 12, y: 28, width: 236, height: 7, rx: 3, fill: '#8A6A44', ...TR, 'stroke-width': 1.2 }),
    // planta
    s('g', { class: 'ce-folhas' },
      s('path', { d: 'M120 440C90 410 86 368 100 346C114 372 122 404 122 440Z', fill: '#4E7E5C', ...TR }),
      s('path', { d: 'M128 440C130 402 148 374 176 366C168 398 152 424 128 440Z', fill: '#6B9A74', ...TR }),
      s('path', { d: 'M124 440C116 404 122 378 136 360C144 386 136 418 124 440Z', fill: '#5E8C6A', ...TR })),
    s('path', { d: 'M98 436h54l-8 70h-38Z', fill: '#F7F0E2', ...TR }),
    s('path', { d: 'M100 452h50', stroke: '#B4643A', 'stroke-width': 3 }));
  return svg;
}

export function paredeDireita() {
  const svg = s('svg', { viewBox: '0 0 260 520', class: 'parede parede-d', focusable: 'false' });
  const livros = [];
  [[150, '#1F4D3F', '#2F5D8A', '#B4643A', '#E8D9B8', '#1F4D3F', '#8E4A26', '#2F5D8A', '#C9A55C'], [250, '#2F5D8A', '#E8D9B8', '#B4643A', '#1F4D3F', '#C9A55C', '#8E4A26', '#1F4D3F'], [350, '#8E4A26', '#1F4D3F', '#E8D9B8', '#2F5D8A', '#B4643A', '#1F4D3F', '#E8D9B8', '#2F5D8A'], [450, '#B4643A', '#1F4D3F', '#2F5D8A', '#E8D9B8', '#8E4A26']].forEach(([base, ...cores]) => {
    let x = 46;
    cores.forEach((c, k) => {
      const w = 14 + ((k * 5) % 8), hh = 60 + ((k * 11) % 22);
      livros.push(s('rect', { x, y: base - hh, width: w, height: hh, rx: 2, fill: c, ...TR, 'stroke-width': 1.2 }), s('path', { d: `M${x + 3} ${base - hh + 12}h${w - 6}`, stroke: '#FFFCF4', 'stroke-width': 1.2, opacity: .6 }));
      x += w + 2;
    });
  });
  svg.append(
    // quadro com gráfico
    s('rect', { x: 50, y: 0, width: 160, height: 26, rx: 2, fill: 'none' }),
    s('rect', { x: 34, y: 56, width: 196, height: 400, fill: '#EADBC0', ...TR }),
    ...[150, 250, 350, 450].map(y => s('rect', { x: 34, y, width: 196, height: 8, fill: '#B98B5E', ...TR, 'stroke-width': 1.2 })),
    ...livros,
    // globo em cima da estante
    s('path', { d: 'M120 56l-8-6h32l-8 6Z', fill: '#8A6A44', ...TR, 'stroke-width': 1.2 }),
    s('circle', { cx: 128, cy: 28, r: 20, fill: '#7FA7C4', ...TR }),
    s('path', { d: 'M114 20q8 4 6 12q-6 4-2 10M134 12q-4 10 6 12q6 6 2 14', fill: 'none', stroke: '#5E8C6A', 'stroke-width': 3 }),
    s('path', { d: 'M104 22Q128 -4 152 34', fill: 'none', stroke: '#C9A55C', 'stroke-width': 2 }),
    s('rect', { x: 26, y: 456, width: 212, height: 64, fill: '#8A5A3A', ...TR }),
    s('path', { d: 'M132 466v44', stroke: '#5A3721', 'stroke-width': 1.4 }),
    s('circle', { cx: 122, cy: 488, r: 3, fill: '#C9A55C' }), s('circle', { cx: 142, cy: 488, r: 3, fill: '#C9A55C' }));
  return svg;
}

// Faixa ilustrada no topo de telas como Caderno e Revisão: a sala do instituto onde aquilo acontece
export function faixaSala(tipo) {
  const svg = s('svg', { viewBox: '0 0 1300 150', class: 'faixa-sala', 'aria-hidden': 'true', focusable: 'false', preserveAspectRatio: 'xMidYMax slice' });
  svg.append(
    s('rect', { width: 1300, height: 150, fill: '#F1E7D3' }),
    s('rect', { y: 112, width: 1300, height: 38, fill: '#E3D3B4' }), s('path', { d: 'M0 112H1300', stroke: '#C9B48E', 'stroke-width': 3 }));
  // estantes ao longo da parede
  for (let k = 0; k < 13; k++) {
    const x = 20 + k * 100;
    if (k === 7 || (tipo === 'revisao' && k === 6)) continue;
    svg.append(s('rect', { x, y: 18, width: 82, height: 94, fill: '#EADBC0', ...TR, 'stroke-width': 1.2 }),
      ...[50, 82].map(y => s('rect', { x, y, width: 82, height: 5, fill: '#B98B5E', ...TR, 'stroke-width': 1 })));
    ['#1F4D3F', '#2F5D8A', '#B4643A', '#E8D9B8', '#8E4A26', '#C9A55C'].forEach((c, i) => {
      const bx = x + 4 + i * 12.5, alto = 22 + ((i + k) % 3) * 4;
      svg.append(s('rect', { x: bx, y: 50 - alto, width: 10, height: alto, fill: c, stroke: '#1E2B2A', 'stroke-width': .8 }),
        s('rect', { x: bx, y: 82 - (alto - 2), width: 10, height: alto - 2, fill: ['#8E4A26', '#E8D9B8', '#1F4D3F', '#B4643A', '#2F5D8A', '#C9A55C'][i], stroke: '#1E2B2A', 'stroke-width': .8 }));
    });
  }
  if (tipo === 'revisao') {
    // relógio grande e um quadro de cartões no meio
    svg.append(s('rect', { x: 614, y: 22, width: 92, height: 86, rx: 4, fill: '#1F4D3F', ...TR }),
      ...[[624, 32], [662, 32], [624, 68], [662, 68]].map(([x, y], i) => s('rect', { x, y, width: 32, height: 28, rx: 2, fill: i === 1 ? '#F2C98A' : '#FFFCF4', transform: `rotate(${[-3, 2, 3, -2][i]} ${x + 16} ${y + 14})` })));
  }
  // placa
  const nome = tipo === 'revisao' ? L('SALA DE REVISÃO', 'REVIEW ROOM') : tipo === 'certificado' ? L('SALA DO CONSELHO', 'BOARD ROOM') : L('BIBLIOTECA DO INSTITUTO', 'INSTITUTE LIBRARY');
  svg.append(s('use', { href: '#raposa-fox', x: 718, y: 26, width: 84, height: 100 }),
    s('rect', { x: 530, y: 124, width: 240, height: 22, rx: 3, fill: '#1F4D3F', ...TR }),
    s('text', { x: 650, y: 139, 'text-anchor': 'middle', class: 'faixa-placa' }, nome));
  return svg;
}
