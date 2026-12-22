# Fox.fin

**Model. Forecast. Decide.**
Curso de modelagem financeira e Excel grátis, em forma de jogo, da [Code Fauna](https://yucavalcante.com/code-fauna/). Open source, em português e inglês, Nº 27 do portfólio (Code Fauna Studio).

**Jogar:** [yucavalcante.com/fox-fin/](https://yucavalcante.com/fox-fin/) · **Ementa:** [yucavalcante.com/fox-fin/ementa/](https://yucavalcante.com/fox-fin/ementa/)

## O jogo

O Instituto Meridian recebe propostas de expansão de empresas fictícias. A raposa analista Fox acompanha você desde as premissas até a defesa de um modelo financeiro diante do comitê. Você aprende fazendo: prevê o resultado, mexe na planilha, confere com as checagens e leva a regra para o caderno do analista.

- **20 mundos em 4 atos** (Fundamentos, Construção, Diagnóstico, Defesa), do primeiro modelo ao comitê de investimento.
- **No ar: os 20 mundos** (40 missões): o que é um modelo financeiro, unidades, fórmulas auditáveis, checagens, juros compostos, VPL e TIR, juros reais e câmbio (Ato I); contabilidade, receita, custos, capital de giro, CAPEX e dívida (Ato II); as três demonstrações ligadas, orçado contra realizado e forecast, payback e caixa limitado, CAPM e WACC, DCF e múltiplos (Ato III); cenários e sensibilidade, Monte Carlo e estresse de caixa, moedas e normas (CPC/IFRS e US GAAP), auditoria e referência circular, e o projeto final Meridian Expansion diante do comitê, avaliado por rubrica (Ato IV).
- **Bancadas interativas:** uma planilha de verdade no navegador (entradas, fórmulas com referências, barra `fx`, "mostrar fórmulas" e checagens que acendem), um gráfico de juros simples × compostos, a linha do tempo do VPL com a taxa de desconto móvel e a comparação entre o atalho e a conta certa de taxas.
- **Jornada no estilo Coral.py e Silk.web:** início com a Fox viva, XP, níveis (de Estágio a Voz no comitê), sequência de dias, conquistas, revisão espaçada (Leitner), diagnóstico "Já sei um pouco", sons que podem ser desligados e certificado com código de validação para quem entra com conta.
- Casos, empresas e taxas são fictícios e datados. O jogo ensina método; não é recomendação de investimento nem consultoria tributária.

A referência oficial é o GDD conceitual, no hub da Code Fauna: [docs/gdd/fox-fin.md](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/fox-fin.md).

## Estrutura

| Caminho | O que é |
| --- | --- |
| `index.html`, `js/jogo/` | o jogo (HTML e módulos JavaScript, sem build) |
| `ementa/` | página da ementa, **gerada** por `ferramentas/gerar_pagina.py` a partir de `ferramentas/conteudo.py` |
| `conteudo/` | missões em JSON, **geradas** por `ferramentas/gerar_missoes.py`, que junta os lotes `ferramentas/mundos_*.py` (as contas são conferidas por `assert`) |
| `aulas/` | aulas abertas para busca, **geradas** por `ferramentas/gerar_aulas.py` |
| `supabase/esquema.sql` | tabela `progresso_fin`, linha do certificado (sigla FFN, mínimo = número de missões) e métricas |
| `testes/` | `e2e.js` (ementa), `jogo.mjs` (um navegador joga todas as missões) e `acessibilidade.mjs` (axe, WCAG 2.2 AA) |

## Rodar localmente

```sh
python3 -m http.server 8765
# abra http://localhost:8765/
npm i --no-save playwright axe-core@4
node testes/e2e.js http://localhost:8765/
node testes/jogo.mjs http://localhost:8765/
node testes/acessibilidade.mjs http://localhost:8765/
```

Veja também [ACESSIBILIDADE.md](ACESSIBILIDADE.md), [CONTRIBUTING.md](CONTRIBUTING.md) e [SECURITY.md](SECURITY.md).

## Licenças

- Código: [GNU AGPL-3.0](LICENSE).
- Conteúdo, textos e arte: [CC BY-NC-SA 4.0](LICENSE-CONTEUDO).
- Fontes (Source Serif 4, Atkinson Hyperlegible, IBM Plex Mono): SIL Open Font License, arquivos em `fontes/`.
- supabase-js 2.119.2 (só para a conta opcional): MIT, em `js/vendor/`.
- Nomes e logos da Code Fauna seguem a [política de marca](https://github.com/YUCAVALCANTE/code-fauna/blob/main/MARCA.md).

Decisões da coleção: [0009 (licenças)](https://github.com/YUCAVALCANTE/code-fauna/blob/main/decisoes/0009-licencas-da-colecao.md) e [0012 (33 jogos)](https://github.com/YUCAVALCANTE/code-fauna/blob/main/decisoes/0012-colecao-planejada-com-31-jogos.md).
