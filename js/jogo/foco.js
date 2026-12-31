// Fox.fin: tela focada das lições, missões e do diagnóstico (o mesmo jeito do Coral.py e do Silk.web):
// topo com "fechar", trilha e contador; barra de progresso; conteúdo no centro; botão principal fixo embaixo.
// Tudo acontece dentro de uma sala do Instituto Meridian: parede com janela e estante, e o botão fica na mesa, ao lado da Fox.
import { oiDaTela } from './espera.js';
import { L } from './i18n.js';
import { h, limpar, icone } from './ui.js';
import { foxAnimado } from './mascote.js';
import { paredeEsquerda, paredeDireita } from './cena.js';

export function abrirFoco(raiz, { trilha, contador, mundo = null, fechar = '#/' }) {
  document.body.classList.add('em-foco');
  const barra = h('div', { class: 'foco-barra-int' });
  const corpo = h('div', { class: 'foco-corpo' });
  const rodape = h('div', { class: 'foco-rodape-int' });
  const cont = h('p', { class: 'foco-contador' }, contador || '');
  const fox = foxAnimado({ tamanho: 'mesa' });
  limpar(raiz).append(h('div', { class: 'foco' },
    h('header', { class: 'foco-topo' },
      h('a', { class: 'foco-fechar', href: fechar, 'aria-label': L('Fechar e voltar ao início', 'Close and go back home') }, icone('fechar')),
      h('a', { class: 'voltar-cf foco-cf', href: '/code-fauna/', 'aria-label': L('Voltar para a Code Fauna', 'Back to Code Fauna') }, h('span', { 'aria-hidden': 'true' }, '<'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
      h('p', { class: 'foco-trilha' }, h('b', {}, 'Fox.fin'), h('span', { 'aria-hidden': 'true' }, ' / '), h('span', { class: 'visualmente-oculto' }, ' · '), trilha || ''),
      cont),
    h('div', { class: 'foco-barra', role: 'progressbar', 'aria-label': L('Progresso', 'Progress'), 'aria-valuemin': '0', 'aria-valuemax': '100', 'aria-valuenow': '0' }, barra),
    // a sala do instituto em volta: parede, janela, estante e a mesa embaixo com a Fox
    h('div', { class: 'foco-cenario', 'aria-hidden': 'true' }, paredeEsquerda(), paredeDireita()),
    h('div', { class: 'foco-conteudo' }, corpo),
    // embaixo da lição, onde sobrava espaço vazio: a sala do mundo, atrás da mesa da Fox
    mundo ? h('div', { class: 'foco-paisagem', 'aria-hidden': 'true' }, h('img', { src: `img/maquete/sala-${mundo.numero}.webp`, alt: '', draggable: 'false' })) : null,
    h('footer', { class: 'foco-rodape' }, h('div', { class: 'foco-mesa' },
      h('div', { class: 'foco-mesa-fox' }, fox.el), rodape))));
  oiDaTela(raiz.firstChild, () => [fox.el], () => { fox.reagir('feliz'); fox.falar(1400); });
  const caixaBarra = barra.parentElement;
  return {
    corpo, rodape,
    progresso(frac) {
      const p = Math.max(0, Math.min(1, frac));
      barra.style.width = `${(p * 100).toFixed(1)}%`;
      caixaBarra.setAttribute('aria-valuenow', String(Math.round(p * 100)));
    },
    contador(txt) { cont.textContent = txt; },
  };
}

export function fecharFoco() { document.body.classList.remove('em-foco'); }
