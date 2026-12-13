"""Conteúdo da ementa do Fox.fin, em português e inglês.

Fonte: GDD conceitual do Fox.fin, v1.0 (dezembro de 2026), no hub da Code Fauna (docs/gdd/fox-fin.md).
Mudanças de currículo começam no GDD, não aqui. Os atos repetem a progressão do GDD
(reconhecer e interpretar, aplicar e construir, comparar e diagnosticar, integrar e defender), cinco mundos cada.
"""

ATOS = [
    {
        "no": ("Ato I", "Act I"), "nome": "Foundations", "sub": ("Reconhecer e interpretar", "Recognise and interpret"),
        "meta": ("Entender o que um modelo responde, montar uma planilha que se explica, trazer valores de datas diferentes para a mesma data e separar inflação, juros e moeda.",
                 "Understand what a model answers, build a spreadsheet that explains itself, bring values from different dates to the same date and separate inflation, interest and currency."),
        "mundos": [
            ("01", "Foundations", ("Objetivo do modelo, premissas, horizonte e unidades.", "Model purpose, assumptions, horizon and units."),
             ("Separar entradas, cálculos e saídas.", "Separate inputs, calculations and outputs.")),
            ("02", "Sheets", ("Referências, fórmulas, checagens e organização.", "References, formulas, checks and layout."),
             ("Construir uma planilha auditável.", "Build an auditable spreadsheet.")),
            ("03", "Time Value", ("Juros simples e compostos, valor presente e valor futuro.", "Simple and compound interest, present and future value."),
             ("Comparar fluxos em datas diferentes.", "Compare cash flows on different dates.")),
            ("04", "Economy", ("Inflação, juros reais e nominais, moeda e câmbio.", "Inflation, real and nominal rates, currency and exchange rates."),
             ("Converter premissas sem misturar unidades.", "Convert assumptions without mixing units.")),
            ("05", "Accounting", ("DRE, balanço, DFC e competência versus caixa.", "Income statement, balance sheet, cash flow statement and accrual versus cash."),
             ("Classificar transações e reconciliar saldos.", "Classify transactions and reconcile balances.")),
        ],
        "checkpoint": ("Uma empresa fictícia entrega uma planilha bagunçada com premissas misturadas a fórmulas, taxas mensais e anuais lado a lado e valores em reais e em mil reais. Você separa entradas, cálculos e saídas, cria as checagens e traz os fluxos para a mesma data.",
                       "A fictional company hands over a messy spreadsheet with assumptions mixed into formulas, monthly and annual rates side by side and values in reais and thousands of reais. You separate inputs, calculations and outputs, add checks and bring the cash flows to the same date."),
        "mitos": [
            ("Multiplicar a taxa mensal por 12 não dá a taxa anual.", "Multiplying the monthly rate by 12 does not give the annual rate."),
            ("Juro real não é juro nominal menos inflação: é uma divisão.", "The real rate is not the nominal rate minus inflation: it is a division."),
            ("Lucro não é caixa.", "Profit is not cash."),
            ("Número digitado dentro de fórmula é premissa escondida.", "A number typed inside a formula is a hidden assumption."),
        ],
    },
    {
        "no": ("Ato II", "Act II"), "nome": "Build", "sub": ("Aplicar e construir", "Apply and build"),
        "meta": ("Projetar a operação mês a mês: receitas a partir de volume e preço, custos e margem, capital de giro, ativos e financiamento.",
                 "Project the operation month by month: revenue from volume and price, costs and margin, working capital, assets and funding."),
        "mundos": [
            ("06", "Revenue", ("Volume, preço, mix, sazonalidade e churn.", "Volume, price, mix, seasonality and churn."),
             ("Projetar receitas mensais.", "Project monthly revenue.")),
            ("07", "Costs", ("Custos fixos e variáveis, margem e ponto de equilíbrio.", "Fixed and variable costs, margin and break-even."),
             ("Projetar custos e margem de contribuição.", "Project costs and contribution margin.")),
            ("08", "Working Capital", ("Estoque, recebíveis, fornecedores e ciclo de caixa.", "Inventory, receivables, payables and the cash cycle."),
             ("Projetar o capital de giro.", "Project working capital.")),
            ("09", "Assets", ("CAPEX, depreciação, amortização e manutenção.", "CAPEX, depreciation, amortisation and maintenance."),
             ("Construir o calendário de ativos.", "Build the asset schedule.")),
            ("10", "Funding", ("Dívida, amortização, juros, equity e covenants.", "Debt, repayment, interest, equity and covenants."),
             ("Montar o cronograma de financiamento.", "Build the funding schedule.")),
        ],
        "checkpoint": ("Você liga receitas, custos, CAPEX, capital de giro e dívida de uma expansão de 60 meses e mostra, mês a mês, de onde vem e para onde vai o caixa.",
                       "You connect revenue, costs, CAPEX, working capital and debt for a 60-month expansion and show, month by month, where cash comes from and where it goes."),
        "mitos": [
            ("Crescer receita pode consumir caixa.", "Growing revenue can consume cash."),
            ("Depreciação não sai do caixa, mas o CAPEX sai.", "Depreciation does not leave the cash account, but CAPEX does."),
            ("Custo fixo não é custo que nunca muda.", "A fixed cost is not a cost that never changes."),
        ],
    },
    {
        "no": ("Ato III", "Act III"), "nome": "Diagnose", "sub": ("Comparar e diagnosticar", "Compare and diagnose"),
        "meta": ("Fechar as três demonstrações, comparar orçamento com realizado e avaliar projetos com uma taxa coerente com o fluxo.",
                 "Close the three statements, compare budget with actuals and appraise projects with a rate consistent with the cash flow."),
        "mundos": [
            ("11", "Three Statements", ("Integração de DRE, balanço e DFC.", "Linking the income statement, balance sheet and cash flow statement."),
             ("Fechar o balanço e reconciliar o caixa.", "Balance the balance sheet and reconcile cash.")),
            ("12", "Planning", ("Orçamento, forecast, rolling forecast e variações.", "Budget, forecast, rolling forecast and variances."),
             ("Atualizar projeções com o realizado.", "Update projections with actuals.")),
            ("13", "Project Finance", ("VPL, TIR, payback e restrições de caixa.", "NPV, IRR, payback and cash constraints."),
             ("Avaliar um projeto empresarial.", "Appraise a business project.")),
            ("14", "Cost of Capital", ("CAPM, risco país, custo da dívida e WACC.", "CAPM, country risk, cost of debt and WACC."),
             ("Construir uma taxa consistente com o fluxo.", "Build a rate consistent with the cash flow.")),
            ("15", "Valuation", ("DCF, valor terminal, múltiplos e ponte EV/equity.", "DCF, terminal value, multiples and the EV-to-equity bridge."),
             ("Avaliar uma empresa fictícia.", "Value a fictional company.")),
        ],
        "checkpoint": ("Duas propostas de expansão chegam com VPLs parecidos, mas taxas, moedas e premissas diferentes. Você deixa as duas na mesma base e diz qual comparação se sustenta.",
                       "Two expansion proposals arrive with similar NPVs but different rates, currencies and assumptions. You put both on the same basis and say which comparison holds up."),
        "mitos": [
            ("TIR maior não quer dizer projeto melhor.", "A higher IRR does not mean a better project."),
            ("Juros não entram no fluxo descontado pelo WACC.", "Interest does not go into a cash flow discounted at the WACC."),
            ("Valor terminal grande pede premissas ainda mais justificadas.", "A large terminal value calls for even better-justified assumptions."),
        ],
    },
    {
        "no": ("Ato IV", "Act IV"), "nome": "Defend", "sub": ("Integrar e defender", "Integrate and defend"),
        "meta": ("Testar cenários e riscos, adaptar o modelo a outros mercados, auditar e defender uma recomendação diante do comitê.",
                 "Test scenarios and risks, adapt the model to other markets, audit it and defend a recommendation before the committee."),
        "mundos": [
            ("16", "Scenarios", ("Base, otimista, adverso e sensibilidade.", "Base, upside, downside and sensitivity."),
             ("Isolar o impacto de cada premissa.", "Isolate the impact of each assumption.")),
            ("17", "Risk", ("Probabilidade, Monte Carlo e stress tests.", "Probability, Monte Carlo and stress tests."),
             ("Explorar a distribuição de resultados.", "Explore the distribution of outcomes.")),
            ("18", "Global", ("BRL, USD e EUR; IFRS, CPC e US GAAP.", "BRL, USD and EUR; IFRS, CPC and US GAAP."),
             ("Adaptar o modelo a mercados e critérios contábeis.", "Adapt the model to markets and accounting standards.")),
            ("19", "Audit", ("Checagens, documentação, fontes e integridade.", "Checks, documentation, sources and integrity."),
             ("Detectar inconsistências e circularidade.", "Detect inconsistencies and circularity.")),
            ("20", "Committee", ("Projeto final e recomendação empresarial.", "Final project and business recommendation."),
             ("Defender o modelo, os riscos e os limites.", "Defend the model, its risks and its limits.")),
        ],
        "checkpoint": ("O comitê do Instituto Meridian faz três objeções: uma sobre premissas, uma sobre risco e uma sobre o mercado. A recomendação pode ser aprovar, aprovar com condições ou não aprovar, desde que bem justificada.",
                       "The Meridian Institute committee raises three objections: one on assumptions, one on risk and one on the market. The recommendation may be to approve, approve with conditions or decline, as long as it is well justified."),
        "extensoes": ("Taxas, tributos e regras mudam por país e por data: cada caso declara o seu regime e a data-base. O curso ensina diferenças, não presta consultoria tributária nem recomenda investimentos.",
                      "Rates, taxes and rules change by country and by date: each case states its regime and base date. The course teaches differences; it is not tax advice and does not recommend investments."),
    },
]

CICLO = [
    (("Observar", "Observe"), ("Receber o contexto e identificar o problema.", "Receive the context and identify the problem."),
     ("A pergunta de decisão fica clara.", "The decision question becomes clear.")),
    (("Prever", "Predict"), ("Registrar a hipótese e o quanto tem certeza.", "Record the hypothesis and how sure you are."),
     ("Errar a previsão não custa nada.", "A wrong prediction costs nothing.")),
    (("Construir", "Build"), ("Mexer na planilha, na linha do tempo ou na taxa.", "Work the spreadsheet, the timeline or the rate."),
     ("Fórmulas e resultados rastreáveis.", "Traceable formulas and results.")),
    (("Testar", "Test"), ("Comparar o resultado com o critério e com as checagens.", "Compare the result with the criterion and the checks."),
     ("Checagens acendem quando algo não fecha.", "Checks light up when something doesn't add up.")),
    (("Refletir", "Reflect"), ("Explicar o erro, a alternativa e o limite.", "Explain the mistake, the alternative and the limit."),
     ("A regra vai para o caderno do analista.", "The rule goes into the analyst's notebook.")),
    (("Transferir", "Transfer"), ("Resolver um caso novo com menos apoio.", "Solve a new case with less support."),
     ("Nível sobe quando você aplica sozinho.", "Your level rises when you apply it on your own.")),
]

MISSOES = [
    ("A", "13", ("Expansão de uma praça de alimentação", "Expanding a food court"),
     ("Uma operadora avalia abrir um novo espaço comercial: investimento de R$ 300 mil hoje e fluxo de caixa livre de R$ 100 mil no fim de cada ano, por quatro anos, sem valor residual, com taxa de desconto hipotética de 12% ao ano. O VPL dá cerca de R$ 3.735 e a TIR, cerca de 12,59%.",
      "An operator is considering a new retail space: R$ 300k invested today and free cash flow of R$ 100k at the end of each year for four years, no residual value, at a hypothetical 12% annual discount rate. NPV comes to about R$ 3,735 and IRR to about 12.59%."),
     ("A margem pequena exige testar a sensibilidade: com R$ 85 mil por ano o VPL fica negativo. Premissas fictícias, não recomendação de investimento.",
      "The small margin calls for a sensitivity test: at R$ 85k a year NPV turns negative. Fictional assumptions, not investment advice.")),
]

PERSONAGENS = [
    ("fox", "Fox", ("Raposa analista e guia", "Analyst fox and guide"),
     ("Acompanha cada caso no Instituto Meridian, das premissas à defesa diante do comitê. Guia, mas não resolve por você.",
      "Joins every case at the Meridian Institute, from the assumptions to the committee defence. Guides, but doesn't solve it for you.")),
    ("tino", "Tino", ("Analista aprendiz", "Junior analyst"),
     ("Chega com hipóteses incompletas e planilhas apressadas. Os erros dele são os erros que todo mundo comete no começo.",
      "Arrives with incomplete hypotheses and rushed spreadsheets. His mistakes are the ones everyone makes at the start.")),
    ("vera", "Vera", ("Mentora de campo", "Field mentor"),
     ("Questiona resultados bonitos demais e pergunta de onde veio cada premissa.", "Questions results that look too good and asks where each assumption came from.")),
    ("comite", "Comitê", ("Comitê do Instituto Meridian", "Meridian Institute committee"),
     ("Traz os casos novos e decide com base na sua recomendação, nos riscos e nos limites que você declarar.",
      "Brings the new cases and decides on your recommendation, the risks and the limits you state.")),
]

ENTREGAS = [
    (("Premissas", "Assumptions"), ("60 meses; visitantes, conversão, tíquete, crescimento, inflação e câmbio, com data.", "60 months; visitors, conversion, ticket, growth, inflation and exchange rate, all dated.")),
    (("Operação", "Operations"), ("Receita = volume × preço; custos, margem, sazonalidade, CAPEX, depreciação e giro.", "Revenue = volume × price; costs, margin, seasonality, CAPEX, depreciation and working capital.")),
    (("Demonstrações", "Statements"), ("DRE, balanço e DFC integrados; ativo = passivo + patrimônio líquido; caixa final consistente.", "Integrated income statement, balance sheet and cash flow; assets = liabilities + equity; consistent closing cash.")),
    (("Financiamento", "Funding"), ("Calendário de dívida, juros, amortização, equity e restrições de caixa.", "Debt schedule, interest, repayment, equity and cash constraints.")),
    (("Avaliação", "Valuation"), ("VPL, TIR quando interpretável, payback, DCF e múltiplos, com moeda e taxa coerentes.", "NPV, IRR where meaningful, payback, DCF and multiples, with consistent currency and rate.")),
    (("Risco", "Risk"), ("Cenários, sensibilidade de demanda e de custo de capital, stress de caixa.", "Scenarios, demand and cost-of-capital sensitivity, cash stress test.")),
    (("Comitê", "Committee"), ("Memo com recomendação condicional, limites, alternativas e evidências.", "Memo with a conditional recommendation, limits, alternatives and evidence.")),
]

LOCALIZACAO = [
    (("Moeda e formato", "Currency and format"), ("BRL, vírgula decimal; IPCA e Selic em casos datados.", "BRL, decimal comma; IPCA and Selic in dated cases."),
     ("USD/EUR ou moeda local; CPI/HICP e taxas de referência do mercado.", "USD/EUR or local currency; CPI/HICP and the market's reference rates.")),
    (("Contabilidade", "Accounting"), ("DRE, BP e DFC; CPC e regras aplicáveis ao emissor.", "DRE, BP and DFC; CPC and the rules that apply to the issuer."),
     ("Income statement, balance sheet e cash flow; US GAAP ou IFRS.", "Income statement, balance sheet and cash flow; US GAAP or IFRS.")),
    (("Tributos", "Taxes"), ("Regime e base parametrizados; IRPJ/CSLL quando pertinente.", "Parameterised regime and base; IRPJ/CSLL where relevant."),
     ("Imposto corporativo federal e local conforme caso e data, sem taxa universal.", "Federal and local corporate tax by case and date, no universal rate.")),
    (("Valuation", "Valuation"), ("Taxa nominal em BRL com risco coerente.", "Nominal BRL rate with consistent risk."),
     ("Taxa na moeda do fluxo; risco país só quando pertinente, sem duplicar.", "Rate in the cash flow's currency; country risk only where relevant, never twice.")),
]

RUBRICA = [
    (20, ("Compreensão", "Understanding"), ("Explica conceitos e pré-condições.", "Explains concepts and preconditions.")),
    (30, ("Aplicação", "Application"), ("Resolve a tarefa e valida o resultado.", "Solves the task and validates the result.")),
    (30, ("Transferência", "Transfer"), ("Adapta o método a um problema não visto.", "Adapts the method to an unseen problem.")),
    (20, ("Justificativa", "Justification"), ("Comunica limites, escolhas e riscos.", "Communicates limits, choices and risks.")),
]

FRONTEIRAS = [
    ("finch-stat", "Finch.stat", ("Fundamenta a incerteza que os cenários e o risco do Fox.fin usam.", "Grounds the uncertainty used by Fox.fin's scenarios and risk.")),
    ("nautilus-math", "Nautilus.math", ("Porcentagem, potências e funções por trás dos juros compostos.", "Percentages, powers and functions behind compound interest.")),
    ("code-fauna", "Owl.bi", ("Explica resultados históricos com dashboards. O Fox.fin projeta e decide.", "Explains historical results with dashboards. Fox.fin projects and decides.")),
]

REFERENCIAS = [
    ("https://www.coursera.org/specializations/wharton-business-financial-modeling", "Wharton · Business and Financial Modeling"),
    ("https://www.icaew.com/technical/technology/excel-community/excel-community-articles/2020/intro-to-financial-modelling-part-2", "ICAEW · Intro to financial modelling"),
    ("https://www.stlouisfed.org/education/time-value-of-money-online-course-for-teachers-and-students", "St. Louis Fed · Time Value of Money"),
    ("https://dadosabertos.bcb.gov.br/", "Banco Central do Brasil · Dados abertos"),
    ("https://www.ifrs.org/issued-standards/", "IFRS Foundation · Issued standards"),
]
