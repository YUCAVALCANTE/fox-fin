// Fox.fin: regras puras (sem tela), testadas no Node em testes/logica.test.mjs.
// Valor do dinheiro no tempo, taxas, o mini motor de fórmulas da planilha, metas das bancadas e níveis.

// ---------- valor do dinheiro no tempo ----------
export const vf = (vp, i, n) => vp * (1 + i) ** n;            // valor futuro, juros compostos
export const vfSimples = (vp, i, n) => vp * (1 + i * n);       // valor futuro, juros simples
export const vp = (valor, i, n) => valor / (1 + i) ** n;       // valor presente
// VPL: fluxos[0] acontece hoje (t = 0), fluxos[t] no fim do período t
export const vpl = (i, fluxos) => fluxos.reduce((s, c, t) => s + c / (1 + i) ** t, 0);
// TIR por bisseção (fluxos com uma troca de sinal: investimento seguido de entradas)
export function tir(fluxos, lo = -0.99, hi = 10) {
  if (vpl(lo, fluxos) * vpl(hi, fluxos) > 0) return NaN;
  for (let k = 0; k < 200; k++) {
    const m = (lo + hi) / 2;
    if (vpl(m, fluxos) > 0) lo = m; else hi = m;
  }
  return (lo + hi) / 2;
}
// Taxa equivalente entre períodos: de mensal para anual, (1 + i)^12 − 1; de anual para mensal, (1 + i)^(1/12) − 1
export const equivalente = (i, fator) => (1 + i) ** fator - 1;
// Juro real exato (Fisher): (1 + nominal) ÷ (1 + inflação) − 1
export const real = (nominal, inflacao) => (1 + nominal) / (1 + inflacao) - 1;

// ---------- mini motor de fórmulas (sem eval: a CSP não deixa, e é mais seguro) ----------
// Aceita números (ponto decimal), referências (B2), + − × ÷ ^, parênteses, menos unário, % no fim de um número
// e SUM/SOMA(B2:B5) ou SUM(B2;B3). As fórmulas do conteúdo ficam no formato canônico ("=B2*0.08", "=SUM(B2:B5)").
function tokens(txt) {
  const out = [];
  const s = txt.replace(/^=/, '');
  let i = 0;
  while (i < s.length) {
    const c = s[i];
    if (/\s/.test(c)) { i++; continue; }
    if (/[0-9.]/.test(c)) {
      let j = i; while (j < s.length && /[0-9.]/.test(s[j])) j++;
      let v = Number(s.slice(i, j));
      if (s[j] === '%') { v /= 100; j++; }
      out.push({ t: 'n', v }); i = j; continue;
    }
    if (/[A-Za-z]/.test(c)) {
      let j = i; while (j < s.length && /[A-Za-z0-9]/.test(s[j])) j++;
      const w = s.slice(i, j).toUpperCase();
      out.push(/^[A-Z]+[0-9]+$/.test(w) ? { t: 'r', v: w } : { t: 'f', v: w }); i = j; continue;
    }
    if ('+-*/^():;,'.includes(c)) { out.push({ t: c }); i++; continue; }
    throw new Error(`caractere inesperado: ${c}`);
  }
  return out;
}
function intervalo(a, b) {
  const [, ca, la] = a.match(/^([A-Z]+)([0-9]+)$/), [, cb, lb] = b.match(/^([A-Z]+)([0-9]+)$/);
  const refs = [];
  for (let c = ca.charCodeAt(0); c <= cb.charCodeAt(0); c++)
    for (let l = Number(la); l <= Number(lb); l++) refs.push(String.fromCharCode(c) + l);
  return refs;
}
export function avaliar(formula, ler) {
  const tk = tokens(formula);
  let p = 0;
  const olha = () => tk[p], come = t => { if (tk[p]?.t !== t) throw new Error(`esperava ${t}`); return tk[p++]; };
  function soma() { let v = termo(); while (olha()?.t === '+' || olha()?.t === '-') { const o = tk[p++].t; const w = termo(); v = o === '+' ? v + w : v - w; } return v; }
  function termo() { let v = pot(); while (olha()?.t === '*' || olha()?.t === '/') { const o = tk[p++].t; const w = pot(); v = o === '*' ? v * w : v / w; } return v; }
  function pot() { const b = unario(); if (olha()?.t === '^') { p++; return b ** pot(); } return b; }
  function unario() { if (olha()?.t === '-') { p++; return -unario(); } if (olha()?.t === '+') { p++; return unario(); } return fator(); }
  function fator() {
    const k = olha();
    if (!k) throw new Error('fórmula incompleta');
    if (k.t === 'n') { p++; return k.v; }
    if (k.t === 'r') { p++; return ler(k.v); }
    if (k.t === '(') { p++; const v = soma(); come(')'); return v; }
    if (k.t === 'f') {
      p++; come('(');
      const vals = [];
      while (olha() && olha().t !== ')') {
        if (olha().t === 'r' && tk[p + 1]?.t === ':') { const a = tk[p].v; p += 2; const b = come('r').v; intervalo(a, b).forEach(r => vals.push(ler(r))); }
        else vals.push(soma());
        if (olha()?.t === ';' || olha()?.t === ',') p++;
      }
      come(')');
      if (k.v === 'SUM' || k.v === 'SOMA') return vals.reduce((s, x) => s + x, 0);
      throw new Error(`função desconhecida: ${k.v}`);
    }
    throw new Error('fórmula inválida');
  }
  const v = soma();
  if (p !== tk.length) throw new Error('sobrou texto na fórmula');
  return v;
}
// Referências usadas por uma fórmula (para destacar as células que ela lê)
export const referencias = formula => [...new Set(tokens(formula).filter(k => k.t === 'r').map(k => k.v))];
// Uma fórmula tem número de negócio digitado dentro? (constantes como 1, 12 e 100 são toleradas)
export const temNumeroFixo = formula => tokens(formula).some(k => k.t === 'n' && ![0, 1, 12, 100].includes(k.v));
// Fórmula para mostrar: em PT, vírgula decimal e SOMA; ponto e vírgula entre argumentos
export function mostrarFormula(f, lang = 'pt') {
  if (lang === 'en') return f;
  return f.replace(/SUM\(/g, 'SOMA(').replace(/(\d)\.(\d)/g, '$1,$2');
}

// Calcula todas as células de uma planilha (em ordem, com dependências resolvidas por recursão e proteção de ciclo)
export function calcularPlanilha(celulas, valores = {}) {
  const def = Object.fromEntries(celulas.map(c => [c.ref, c]));
  const res = {}, visitando = new Set();
  const ler = ref => {
    if (ref in res) return res[ref];
    const c = def[ref];
    if (!c) return 0;
    if (visitando.has(ref)) throw new Error(`referência circular em ${ref}`);
    visitando.add(ref);
    const v = c.formula ? avaliar(c.formula, ler) : (ref in valores ? valores[ref] : c.valor);
    visitando.delete(ref);
    res[ref] = v;
    return v;
  };
  celulas.forEach(c => ler(c.ref));
  return res;
}
export const checkFecha = v => Math.abs(v) < 1e-6;

// ---------- risco: sorteios reprodutíveis para a simulação de Monte Carlo ----------
// Gerador com semente (mulberry32) e normal padrão por Box-Muller: a mesma semente dá sempre os mesmos sorteios,
// então a simulação é igual para todo mundo e o teste consegue conferir.
export function sorteador(semente = 1) {
  let a = semente >>> 0;
  const u = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  return () => { const u1 = Math.max(u(), 1e-12), u2 = u(); return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2); };
}
// VPL de cada cenário: o fluxo anual varia com a demanda (1 + desvio × z), o mesmo z em todos os anos do cenário
export function simularVPL({ investimento, fluxo, anos, taxa, desvio, n = 1000, semente = 7 }) {
  const z = sorteador(semente);
  let anuidade = 0;
  for (let t = 1; t <= anos; t++) anuidade += 1 / (1 + taxa) ** t;
  return Array.from({ length: n }, () => -investimento + fluxo * Math.max(0, 1 + desvio * z()) * anuidade);
}

// ---------- formatos ----------
// Arredonda para exibir (vírgula em PT); casas fixas quando fixo = true
export function fmt(x, casas = 1, lang = 'pt') {
  if (x == null || Number.isNaN(x)) return '—';
  const s = (Math.round(x * 10 ** casas) / 10 ** casas).toFixed(casas).replace(/\.0+$|(\.\d*?)0+$/, '$1');
  return lang === 'en' ? s : s.replace('.', ',');
}
// Número com separador de milhar: 31200 → "31.200" (PT) ou "31,200" (EN)
export function milhar(x, casas = 0, lang = 'pt') {
  if (x == null || Number.isNaN(x)) return '—';
  const neg = x < 0, a = Math.abs(x);
  const [int, dec] = a.toFixed(casas).split('.');
  const sep = lang === 'en' ? ',' : '.', dsep = lang === 'en' ? '.' : ',';
  const g = int.replace(/\B(?=(\d{3})+(?!\d))/g, sep);
  return `${neg ? '−' : ''}${g}${dec ? dsep + dec : ''}`;
}
export function moeda(x, lang = 'pt', casas = null) {
  const c = casas ?? (Math.abs(x - Math.round(x)) > 0.004 ? 2 : 0);
  const s = milhar(x, c, lang);
  return s.startsWith('−') ? `−R$ ${s.slice(1)}` : `R$ ${s}`;
}
export function pct(x, lang = 'pt', casas = 2) {
  return `${fmt(x * 100, casas, lang)}%`;
}
// Lê um número digitado em PT ou EN ("12,5", "12.5", "1.200", "1,200.50", "R$ 3.000", "−5", "12%")
// Em EN a vírgula é sempre separador de milhar; em PT, decimal (a não ser que haja várias).
export function lerNumero(txt, lang = 'pt') {
  let s = String(txt ?? '').trim().replace(/\s/g, '').replace(/^R\$/i, '').replace(/^US\$/i, '').replace(/%$/, '').replace(/[−–]/g, '-');
  if (!s) return null;
  if (lang === 'en') s = s.replace(/,/g, '');
  const nV = (s.match(/,/g) || []).length, nP = (s.match(/\./g) || []).length;
  if (nV && nP) s = s.lastIndexOf(',') > s.lastIndexOf('.') ? s.replace(/\./g, '').replace(',', '.') : s.replace(/,/g, ''); // o último separador é o decimal
  else if (nV > 1) s = s.replace(/,/g, '');                                   // 1,200,000
  else if (nV === 1) s = s.replace(',', '.');                                 // 12,68 (vírgula decimal)
  else if (nP > 1 || /^[-+]?[1-9]\d{0,2}\.\d{3}$/.test(s)) s = s.replace(/\./g, ''); // 54.000 ou 1.200.000 (milhar)
  if (!/^[-+]?(\d+\.?\d*|\.\d+)$/.test(s)) return null;
  return Number(s);
}

// ---------- respostas numéricas ----------
export const valorEsperado = resp => resp.valor;
// Confere um número digitado: tolerância absoluta (tol) em torno do esperado
export function conferirNumero(txt, resp, lang = 'pt') {
  const x = lerNumero(txt, lang);
  if (x == null) return { ok: false, motivo: 'invalido' };
  const alvo = valorEsperado(resp);
  const tol = resp.tol ?? 0.05;
  if (Math.abs(x - alvo) <= tol + 1e-9) return { ok: true, x, alvo };
  const erro = (resp.erros || []).find(e => Math.abs(x - e.valor) <= (e.tol ?? tol) + 1e-9);
  return { ok: false, motivo: erro ? 'conhecido' : 'longe', erro, x, alvo };
}

// ---------- calibração das previsões ----------
// previsoes: lista de { conf: 1 | 2 | 3, certa: bool }. Devolve, por nível de certeza, quantas e quantas certas.
export function calibracao(previsoes) {
  const niveis = [1, 2, 3].map(conf => {
    const l = previsoes.filter(p => p.conf === conf);
    return { conf, total: l.length, certas: l.filter(p => p.certa).length };
  });
  const surpresas = previsoes.filter(p => p.conf === 3 && !p.certa).length;
  return { niveis, surpresas, total: previsoes.length };
}

// ---------- nível e XP (como no Sepia.lab, no Mole.sql e no Fox.fin) ----------
// 1 Reconhecer: concluiu, mas abriu algum exemplo resolvido; 2 Aplicar: sem exemplo; 3 Transferir: e resolveu o caso novo sem exemplo.
export function nivel(reg, totalEtapas) {
  if (!reg || !reg.concluida) return 0;
  const etapas = Object.values(reg.etapas || {});
  if (etapas.length < totalEtapas) return 0;
  if (etapas.some(e => e.demo)) return 1;
  return reg.transf && !reg.transf.demo ? 3 : 2;
}
export function xp(reg) {
  if (!reg) return 0;
  return Object.keys(reg.etapas || {}).length * 10 + (reg.transf ? 20 : 0);
}
