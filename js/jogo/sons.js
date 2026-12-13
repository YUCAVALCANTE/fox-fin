// Fox.fin: sons curtos só de ações (acerto, erro, conclusão), gerados na hora pelo Web Audio (sem arquivos).
// Ficam desligáveis nos Ajustes (a escolha fica salva) e só começam depois do primeiro clique ou tecla,
// como os navegadores pedem. Nunca carregam informação sozinhos: todo retorno também aparece em texto.
import * as E from './estado.js';

let ctx = null, liberado = false;
const liberar = () => { liberado = true; removeEventListener('pointerdown', liberar); removeEventListener('keydown', liberar); };
addEventListener('pointerdown', liberar);
addEventListener('keydown', liberar);

const ligado = () => E.estado().ajustes.sons !== false;

function nota(freq, inicio, dur, { tipo = 'sine', volume = 0.07 } = {}) {
  const o = ctx.createOscillator(), g = ctx.createGain();
  o.type = tipo;
  o.frequency.setValueAtTime(freq, ctx.currentTime + inicio);
  g.gain.setValueAtTime(0.0001, ctx.currentTime + inicio);
  g.gain.exponentialRampToValueAtTime(volume, ctx.currentTime + inicio + 0.015);
  g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + inicio + dur);
  o.connect(g).connect(ctx.destination);
  o.start(ctx.currentTime + inicio);
  o.stop(ctx.currentTime + inicio + dur + 0.02);
}

const SONS = {
  acerto: () => { nota(660, 0, 0.12, { tipo: 'triangle' }); nota(990, 0.09, 0.2, { tipo: 'triangle' }); },
  erro: () => { nota(220, 0, 0.18, { tipo: 'sine', volume: 0.06 }); nota(185, 0.12, 0.22, { tipo: 'sine', volume: 0.05 }); },
  conclusao: () => { [523, 659, 784, 1047].forEach((f, k) => nota(f, k * 0.1, 0.28, { tipo: 'triangle', volume: 0.06 })); },
  meta: () => { nota(784, 0, 0.1, { tipo: 'sine', volume: 0.05 }); nota(1175, 0.07, 0.16, { tipo: 'sine', volume: 0.05 }); },
};

export function tocar(nome) {
  if (!liberado || !ligado() || !SONS[nome]) return;
  try {
    ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
    if (ctx.state === 'suspended') ctx.resume();
    SONS[nome]();
  } catch { /* sem áudio: segue em silêncio */ }
}
