// Fox.fin: o nome dos mundos. Em português, o nome traduzido vem em destaque e o original em inglês, pequeno, ao lado.
import { L } from './i18n.js';
import { h } from './ui.js';

export const EM_PORTUGUES = {
  'Foundations': 'Fundamentos',
  'Sheets': 'Planilhas',
  'Time Value': 'Valor no tempo',
  'Economy': 'Economia',
  'Accounting': 'Contabilidade',
  'Revenue': 'Receita',
  'Costs': 'Custos',
  'Working Capital': 'Capital de giro',
  'Assets': 'Ativos',
  'Funding': 'Financiamento',
  'Three Statements': 'Três demonstrações',
  'Planning': 'Planejamento',
  'Project Finance': 'Finanças de projetos',
  'Cost of Capital': 'Custo de capital',
  'Valuation': 'Avaliação de empresas',
  'Scenarios': 'Cenários',
  'Risk': 'Risco',
  'Global': 'Exterior',
  'Audit': 'Auditoria',
  'Committee': 'Comitê',
  'Build': 'Construir',
  'Diagnose': 'Diagnosticar',
  'Defend': 'Defender',
};
export const nomeCurto = nome => L(EM_PORTUGUES[nome] || nome, nome);

/** O nome para títulos: traduzido, com o original pequeno ao lado quando os dois são diferentes. */
export function nomeDoMundo(nome) {
  const curto = nomeCurto(nome);
  return h('span', { class: 'nome-mundo' }, curto, curto === nome ? null : h('small', { class: 'nome-en', lang: 'en' }, ` ${nome}`));
}
