"""Fox.fin · missões dos mundos 18 (Global Markets) e 19 (Model Audit).

Mesmo formato das missões de gerar_missoes.py. Empresas e números são fictícios, para ensinar.
Regras contábeis e de mercado citadas valem como referência em 2026 e são marcadas como datadas no texto.
"""
from base_missoes import P, op, termo, cel, num, cats

CAMBIO_1 = 5.00 * 1.045 / 1.025
TAXA_BRL = (1.09 * 1.045 / 1.025 - 1) * 100
assert abs(CAMBIO_1 - 5.0976) < 1e-4 and abs(TAXA_BRL - 11.127) < 1e-3

# ===================================================================================================
# MUNDO 18 · GLOBAL MARKETS
# ===================================================================================================
MERC = cats(("m", "Muda com o mercado", "Changes with the market"), ("i", "Igual em qualquer mercado", "Same in any market"))

moeda = {
    "id": "idioma-nao-e-pais", "mundo": "18", "quem": "fox",
    "titulo": P("Idioma não é país", "Language is not country"),
    "seo": {"slug": "modelo-financeiro-em-moedas-diferentes",
            "titulo": P("Modelo financeiro em duas moedas", "Financial model in two currencies"),
            "descricao": P("Aprenda a comparar projetos em reais e em dólares: câmbio projetado pela inflação, taxa de desconto em cada moeda e o que muda de um país para outro.",
                           "Learn to compare projects in reais and dollars: FX projected from inflation, discount rates in each currency and what changes between countries.")},
    "abertura": P("A Sala do Mundo tem relógios com fusos de São Paulo, Nova York e Londres. A Fox pendura dois mapas: “O comitê vai comparar um quiosque no Brasil com outro nos Estados Unidos. Primeira regra: o modelo pode estar em inglês e o projeto no Brasil. Idioma é como você escreve; jurisdição é onde as regras valem”.",
                  "The World Room has clocks set to São Paulo, New York and London. Fox pins up two maps: “The committee will compare a kiosk in Brazil with one in the United States. First rule: the model can be in English and the project in Brazil. Language is how you write; jurisdiction is where the rules apply”."),
    "licao": {
        "ideia": [P("Num modelo internacional, cada mercado tem sua **moeda**, sua **inflação**, seus **impostos**, suas **normas contábeis** e sua **taxa de desconto**. A lógica do modelo (entradas, cálculos, saídas, checagens, VPL) é a mesma.",
                    "In an international model, each market has its own **currency**, **inflation**, **taxes**, **accounting standards** and **discount rate**. The model's logic (inputs, calculations, outputs, checks, NPV) is the same."),
                  P("Uma referência simples para projetar câmbio é a **paridade de inflação**: a moeda com inflação maior tende a se desvalorizar na diferença. E a regra de ouro: fluxo em reais se desconta com taxa em reais; fluxo em dólares, com taxa em dólares.",
                    "A simple reference for projecting exchange rates is **inflation parity**: the currency with higher inflation tends to weaken by the difference. And the golden rule: cash flow in reais is discounted at a reais rate; cash flow in dollars, at a dollar rate.")],
        "termos": [
            termo("Jurisdição", "Jurisdiction", "O país cujas leis, impostos e normas valem para o projeto.", "The country whose laws, taxes and standards apply to the project.",
                  "Um contrato escrito em inglês para alugar uma loja em Recife segue a lei brasileira.", "A contract written in English to rent a shop in Recife follows Brazilian law."),
            termo("Paridade de inflação", "Inflation parity", "Câmbio futuro ≈ câmbio de hoje × (1 + inflação local) ÷ (1 + inflação estrangeira).", "Future rate ≈ today's rate × (1 + local inflation) ÷ (1 + foreign inflation)."),
            termo("Moeda funcional", "Functional currency", "A moeda principal em que a operação ganha e gasta dinheiro.", "The main currency in which the operation earns and spends money."),
        ],
        "exemplo": {
            "contexto": P("Hoje US$ 1 = **R$ 5,00**. Inflação esperada: **4,5%** no Brasil e **2,5%** nos EUA.", "Today US$ 1 = **R$ 5.00**. Expected inflation: **4.5%** in Brazil and **2.5%** in the US."),
            "passos": [P("Câmbio em 1 ano ≈ 5,00 × 1,045 ÷ 1,025.", "Rate in 1 year ≈ 5.00 × 1.045 ÷ 1.025."),
                       P("≈ **R$ 5,10** por dólar.", "≈ **R$ 5.10** per dollar."),
                       P("É uma referência de longo prazo, não uma previsão do câmbio de amanhã.", "It's a long-run reference, not a forecast of tomorrow's rate.")],
            "conclusao": P("Projeção de câmbio precisa de premissa e fonte, como qualquer outra.", "An exchange-rate projection needs an assumption and a source, like any other."),
        },
        "confira": {
            "pergunta": P("Um modelo escrito em inglês, para um projeto em Curitiba, segue os impostos de…", "A model written in English, for a project in Curitiba, follows the taxes of…"),
            "opcoes": [op("Brasil", "Brazil", True, "Isso: a jurisdição é onde o projeto está.", "Right: the jurisdiction is where the project is."),
                       op("Estados Unidos", "United States", False, "O idioma do modelo não muda o país.", "The model's language doesn't change the country."),
                       op("Depende do idioma do analista", "Depends on the analyst's language", False, "Idioma não é jurisdição.", "Language isn't jurisdiction.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Hoje US$ 1 = **R$ 5,00**. Inflação esperada de **4,5%** no Brasil e **2,5%** nos EUA. Pela paridade de inflação, qual o **câmbio em 1 ano**, em reais por dólar?", "Today US$ 1 = **R$ 5.00**. Expected inflation of **4.5%** in Brazil and **2.5%** in the US. By inflation parity, what is the **rate in 1 year**, in reais per dollar?")],
            "resposta": num(CAMBIO_1, 0.003, [(5 * 1.025 / 1.045, 0.003, "Inverteu: a moeda com mais inflação (o real) se desvaloriza, então o dólar fica mais caro.", "Flipped: the currency with more inflation (the real) weakens, so the dollar gets dearer."),
                                              (5.0, 0.001, "O câmbio não fica parado quando as inflações são diferentes.", "The rate doesn't stand still when inflations differ.")], casas=4, unidade=("R$/US$", "R$/US$")),
            "pistas": [P("Câmbio futuro = câmbio de hoje × (1 + inflação do Brasil) ÷ (1 + inflação dos EUA).", "Future rate = today's rate × (1 + Brazil inflation) ÷ (1 + US inflation)."),
                       P("5,00 × 1,045 ÷ 1,025.", "5.00 × 1.045 ÷ 1.025."),
                       P("Exemplo resolvido: 5,225 ÷ 1,025 ≈ R$ 5,0976 por dólar.", "Worked example: 5.225 ÷ 1.025 ≈ R$ 5.0976 per dollar.")],
            "regra": P("Câmbio projetado é premissa: diga a fonte e o método (paridade de inflação, curva de mercado ou cenário).", "A projected exchange rate is an assumption: state the source and the method (inflation parity, market curve or scenario)."),
        },
        {
            "quem": "vera",
            "pergunta": [P("A Fox vai montar o mesmo modelo para Brasil e EUA. O que **muda com o mercado** e o que fica **igual em qualquer mercado**?", "Fox will build the same model for Brazil and the US. What **changes with the market** and what stays **the same in any market**?")],
            "bancada": {"tipo": "classificar", "titulo": P("Dois mercados, um modelo", "Two markets, one model"), "categorias": MERC, "itens": [
                {"texto": P("**Impostos** sobre o lucro e sobre as vendas", "**Taxes** on profit and on sales"), "certa": "m", "fb": P("Cada país tem os seus, e eles mudam com o tempo.", "Each country has its own, and they change over time.")},
                {"texto": P("**Taxa de desconto** e inflação", "**Discount rate** and inflation"), "certa": "m", "fb": P("Juros e inflação são da moeda e do país.", "Interest and inflation belong to the currency and country.")},
                {"texto": P("**Norma contábil** (CPC ou US GAAP)", "**Accounting standard** (CPC or US GAAP)"), "certa": "m", "fb": P("A norma segue a jurisdição.", "The standard follows the jurisdiction.")},
                {"texto": P("Separar **entradas, cálculos e saídas**", "Separating **inputs, calculations and outputs**"), "certa": "i", "fb": P("Boa estrutura vale em qualquer lugar.", "Good structure works anywhere.")},
                {"texto": P("A lógica do **VPL** e as **checagens**", "The **NPV** logic and the **checks**"), "certa": "i", "fb": P("A matemática não tem passaporte.", "Maths has no passport.")},
            ]},
            "resposta": {"tipo": "meta"},
            "pistas": [P("O que depende de lei, governo ou banco central?", "What depends on law, government or central bank?"),
                       P("O que é só boa prática de modelagem?", "What is just good modelling practice?"),
                       P("Exemplo resolvido: impostos, taxa e norma mudam; estrutura, VPL e checagens ficam.", "Worked example: taxes, rate and standard change; structure, NPV and checks stay.")],
            "regra": P("Separe no modelo as premissas de cada jurisdição (impostos, taxa, norma, moeda) numa aba própria, com data e fonte.", "Keep each jurisdiction's assumptions (taxes, rate, standard, currency) in a tab of their own, with date and source."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Para o projeto americano, descontei os fluxos em **dólares** com a taxa do projeto brasileiro, **15% em reais**. É a mesma empresa, a mesma taxa, né?", "For the US project, I discounted the **dollar** flows at the Brazilian project's rate, **15% in reais**. Same company, same rate, right?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Não: fluxo em dólares se desconta com taxa em dólares; a taxa em reais embute a inflação e o risco do real", "No: dollar flows are discounted at a dollar rate; the reais rate embeds the real's inflation and risk", True,
                   "Isso. Moeda do fluxo e moeda da taxa precisam casar.", "Right. The flow's currency and the rate's currency must match."),
                op("Sim: a empresa é uma só, e a taxa mede o risco dela, não o da moeda em que o fluxo está", "Yes: it's one company, and the rate measures its risk, not that of the currency of the flow", False, "A taxa é da moeda e do risco do fluxo, não do CNPJ.", "The rate belongs to the flow's currency and risk, not the legal entity."),
                op("Sim, se converter o resultado no fim", "Yes, if the result is converted at the end", False, "Converter no fim não corrige a taxa errada no meio.", "Converting at the end doesn't fix the wrong rate in the middle.")]},
            "pistas": [P("Uma taxa de 15% em reais inclui uma inflação de uns 4,5%.", "A 15% reais rate includes inflation of about 4.5%."),
                       P("Os dólares têm outra inflação e outros juros.", "Dollars have different inflation and interest."),
                       P("Exemplo resolvido: desconte os dólares com a taxa em dólares (por exemplo 9%) e só depois compare em uma moeda.", "Worked example: discount the dollars at the dollar rate (e.g. 9%) and only then compare in one currency.")],
            "regra": P("Fluxo e taxa na mesma moeda: reais com reais, dólares com dólares. Converta o VPL, não misture as taxas.", "Flow and rate in the same currency: reais with reais, dollars with dollars. Convert the NPV, don't mix the rates."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("O comitê quer a taxa **em reais** equivalente a **9% em dólares**, com inflação de **4,5%** no Brasil e **2,5%** nos EUA. Quanto dá, em %?", "The committee wants the rate **in reais** equivalent to **9% in dollars**, with inflation of **4.5%** in Brazil and **2.5%** in the US. What is it, in %?")],
        "resposta": num(TAXA_BRL, 0.05, [(11, 0.05, "Somar 9 + 2 é a aproximação. A conta exata multiplica os fatores.", "Adding 9 + 2 is the approximation. The exact calculation multiplies the factors."),
                                          (9, 0.05, "A taxa em reais precisa embutir a diferença de inflação.", "The reais rate needs to embed the inflation gap.")], casas=2, unidade=("%", "%")),
        "pistas": [P("Fator em reais = fator em dólares × (1 + inflação BR) ÷ (1 + inflação EUA).", "Reais factor = dollar factor × (1 + BR inflation) ÷ (1 + US inflation)."),
                   P("1,09 × 1,045 ÷ 1,025 − 1.", "1.09 × 1.045 ÷ 1.025 − 1."),
                   P("Exemplo resolvido: 1,09 × 1,01951 ≈ 1,1113: uns 11,13% em reais.", "Worked example: 1.09 × 1.01951 ≈ 1.1113: about 11.13% in reais.")],
        "regra": P("Para trocar a moeda da taxa, multiplique os fatores: (1 + taxa) × (1 + inflação local) ÷ (1 + inflação estrangeira).", "To change a rate's currency, multiply the factors: (1 + rate) × (1 + local inflation) ÷ (1 + foreign inflation)."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Fluxo em dólares se desconta com…", "Dollar flows are discounted at…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Uma taxa em dólares", "A dollar rate", True, "Isso.", "Right."),
                     op("A taxa do projeto brasileiro", "The Brazilian project's rate", False, "As moedas precisam casar.", "Currencies must match.")]}}],
    "diario": P("Idioma não é jurisdição. Moeda, inflação, impostos, norma e taxa mudam por país; estrutura, VPL e checagens não. Câmbio por paridade de inflação = hoje × (1 + π local) ÷ (1 + π externa). Fluxo e taxa na mesma moeda.",
                "Language isn't jurisdiction. Currency, inflation, taxes, standard and rate change by country; structure, NPV and checks don't. Inflation-parity rate = today × (1 + local π) ÷ (1 + foreign π). Flow and rate in the same currency."),
}

# ---------------------------------------------------------------------------------------------------
normas = {
    "id": "duas-normas-um-negocio", "mundo": "18", "quem": "vera",
    "titulo": P("Duas normas, um negócio", "Two standards, one business"),
    "seo": {"slug": "ifrs-cpc-e-us-gaap-diferencas",
            "titulo": P("IFRS, CPC e US GAAP: diferenças", "IFRS, CPC and US GAAP: differences"),
            "descricao": P("Entenda como CPC, IFRS e US GAAP mudam números como o EBITDA, com exemplo de arrendamento, e por que comparar empresas pede ajustes.",
                           "Understand how CPC, IFRS and US GAAP change figures like EBITDA, with a lease example, and why comparing companies needs adjustments.")},
    "abertura": P("Na estante da Sala do Mundo há dois livros grossos: um verde, “CPC/IFRS”, e um azul, “US GAAP”. A Vera abre os dois na página do aluguel: “O mesmo contrato, o mesmo dinheiro saindo do caixa, e o EBITDA muda. Quem compara empresas sem saber disso compara laranja com tangerina”.",
                  "On the World Room's shelf there are two thick books: a green one, “CPC/IFRS”, and a blue one, “US GAAP”. Vera opens both at the lease page: “The same contract, the same cash going out, and EBITDA changes. Whoever compares companies without knowing this compares oranges with tangerines”."),
    "licao": {
        "ideia": [P("No Brasil, as normas contábeis do **CPC** seguem, na essência, o **IFRS** internacional. Nos Estados Unidos vale o **US GAAP**. As duas famílias se parecem muito, mas algumas diferenças mudam números que o comitê usa, como EBITDA e dívida.",
                    "In Brazil, the **CPC** accounting standards essentially follow the international **IFRS**. In the United States, **US GAAP** applies. The two families are very similar, but some differences change figures the committee uses, such as EBITDA and debt."),
                  P("Um exemplo forte, em 2026: no IFRS 16, quase todo **aluguel** vira ativo e dívida, e a despesa sai como depreciação e juros, **fora do EBITDA**. No US GAAP, o arrendamento **operacional** também vai ao balanço, mas a despesa continua como aluguel, **dentro do EBITDA**.",
                    "A strong example, in 2026: under IFRS 16, almost every **lease** becomes an asset and debt, and the expense shows as depreciation and interest, **outside EBITDA**. Under US GAAP, an **operating** lease also goes on the balance sheet, but the expense stays as rent, **inside EBITDA**."),
                  P("**O que muda em 2027:** o IFRS 18 (no Brasil, CPC 51, aprovado pela Resolução CVM 237) é obrigatório para exercícios iniciados a partir de 1º de janeiro de 2027. A DRE passa a separar receitas e despesas em categorias: **operacional, investimento, financiamento**, tributos sobre o lucro e operações descontinuadas. Ao comparar 2026 com 2027, confira em que formato está cada DRE.",
                    "**What changes in 2027:** IFRS 18 (CPC 51 in Brazil, approved by CVM Resolution 237) is mandatory for financial years starting on or after 1 January 2027. The income statement then splits income and expenses into categories: **operating, investing, financing**, income taxes and discontinued operations. When comparing 2026 with 2027, check which format each income statement uses.")],
        "termos": [
            termo("CPC", "CPC", "Comitê de Pronunciamentos Contábeis: as normas brasileiras, alinhadas ao IFRS.", "Brazil's Accounting Pronouncements Committee: Brazilian standards, aligned with IFRS."),
            termo("US GAAP", "US GAAP", "Princípios contábeis geralmente aceitos nos Estados Unidos.", "Generally accepted accounting principles in the United States."),
            termo("Arrendamento", "Lease", "Contrato de uso de um ativo de outra pessoa, como o aluguel de uma loja.", "A contract to use someone else's asset, such as renting a shop.",
                  "Alugar o ponto no shopping por cinco anos.", "Renting the mall spot for five years."),
        ],
        "exemplo": {
            "contexto": P("Duas redes de café iguais pagam o mesmo aluguel: uma reporta em IFRS, a outra em US GAAP.", "Two identical coffee chains pay the same rent: one reports under IFRS, the other under US GAAP."),
            "passos": [P("Na de IFRS, o aluguel sai do EBITDA (vira depreciação e juros): EBITDA maior.", "Under IFRS, rent leaves EBITDA (it becomes depreciation and interest): higher EBITDA."),
                       P("Na de US GAAP, o aluguel operacional fica no EBITDA: EBITDA menor.", "Under US GAAP, operating rent stays in EBITDA: lower EBITDA."),
                       P("O caixa das duas é igual. Para comparar múltiplos, ajuste uma para a base da outra.", "Both have the same cash. To compare multiples, adjust one to the other's basis.")],
            "conclusao": P("Antes de comparar, pergunte: qual norma, e em que data?", "Before comparing, ask: which standard, and as of when?"),
        },
        "confira": {
            "pergunta": P("No Brasil, as normas do CPC são…", "In Brazil, CPC standards are…"),
            "opcoes": [op("Alinhadas ao IFRS", "Aligned with IFRS", True, "Isso: o Brasil adotou o IFRS por meio do CPC.", "Right: Brazil adopted IFRS through the CPC."),
                       op("Iguais ao US GAAP", "The same as US GAAP", False, "O US GAAP é a norma americana.", "US GAAP is the American standard."),
                       op("Sem relação com nenhuma das duas", "Unrelated to either", False, "O CPC traduz e adapta o IFRS.", "The CPC translates and adapts IFRS.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("Um quiosque tem EBITDA de **R$ 500 mil antes do aluguel** e paga **R$ 120 mil por ano** de aluguel do ponto. No **US GAAP**, como arrendamento operacional, qual o **EBITDA reportado**?", "A kiosk has EBITDA of **R$ 500k before rent** and pays **R$ 120k a year** for the spot. Under **US GAAP**, as an operating lease, what is the **reported EBITDA**?")],
            "resposta": num(380000, 0.5, [(500000, 0.5, "Esse é o EBITDA em IFRS 16, com o aluguel fora. No US GAAP operacional, ele fica dentro.", "That's EBITDA under IFRS 16, with rent outside. Under US GAAP operating, it stays inside."),
                                          (620000, 0.5, "O aluguel é despesa: ele diminui o EBITDA.", "Rent is an expense: it reduces EBITDA.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("No arrendamento operacional do US GAAP, a despesa continua como aluguel, uma despesa operacional.", "In a US GAAP operating lease, the expense stays as rent, an operating expense."),
                       P("EBITDA = 500.000 − aluguel.", "EBITDA = 500,000 − rent."),
                       P("Exemplo resolvido: 500.000 − 120.000 = R$ 380.000. Em IFRS 16, o mesmo quiosque reportaria R$ 500.000.", "Worked example: 500,000 − 120,000 = R$ 380,000. Under IFRS 16, the same kiosk would report R$ 500,000.")],
            "regra": P("Mesmo caixa, EBITDA diferente: com arrendamentos, IFRS 16 e US GAAP operacional não se comparam sem ajuste.", "Same cash, different EBITDA: with leases, IFRS 16 and US GAAP operating don't compare without adjustment."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Achei o múltiplo perfeito: a rede americana vale **10× EBITDA**. Vou aplicar 10× no EBITDA do nosso quiosque brasileiro, em IFRS. Pronto?", "I found the perfect multiple: the US chain is worth **10× EBITDA**. I'll apply 10× to our Brazilian kiosk's EBITDA, under IFRS. Done?")],
            "previsao": {"pergunta": P("O múltiplo americano aplicado ao EBITDA em IFRS tende a…", "The US multiple applied to IFRS EBITDA tends to…"),
                         "opcoes": [P("Superavaliar o quiosque", "Overvalue the kiosk"), P("Subavaliar o quiosque", "Undervalue the kiosk"), P("Dar o mesmo valor", "Give the same value")], "certa": 0,
                         "explica": P("O EBITDA em IFRS 16 não desconta o aluguel, então é maior. Multiplicar por um múltiplo de EBITDA com aluguel dentro infla o valor.", "IFRS 16 EBITDA doesn't deduct rent, so it's bigger. Multiplying by a multiple of rent-inclusive EBITDA inflates the value.")},
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Não: primeiro coloco os dois EBITDAs na mesma base (por exemplo, tirando o aluguel do nosso) e só depois aplico o múltiplo", "No: first I put both EBITDAs on the same basis (e.g. deducting rent from ours) and only then apply the multiple", True,
                   "Isso. E se usar o EBITDA em IFRS 16, some a dívida de arrendamento na ponte do EV para o equity.", "Right. And if you use IFRS 16 EBITDA, include the lease debt in the EV-to-equity bridge."),
                op("Sim: múltiplo é múltiplo", "Yes: a multiple is a multiple", False, "Múltiplo só compara bases iguais.", "A multiple only compares like with like."),
                op("Sim, mas com um desconto de 10% “de segurança” no valor final, que já cobre qualquer diferença entre as normas", "Yes, but with a 10% “safety” discount on the final value, which already covers any difference between standards", False, "Um desconto arbitrário não corrige a diferença de norma.", "An arbitrary discount doesn't fix the difference in standards.")]},
            "pistas": [P("Os dois EBITDAs incluem o aluguel do mesmo jeito?", "Do both EBITDAs treat rent the same way?"),
                       P("O múltiplo americano foi calculado com o aluguel dentro do EBITDA.", "The US multiple was computed with rent inside EBITDA."),
                       P("Exemplo resolvido: 10 × 380 mil (com o aluguel descontado) = R$ 3,8 milhões, e não 10 × 500 mil = R$ 5 milhões.", "Worked example: 10 × 380k (with rent deducted) = R$ 3.8 million, not 10 × 500k = R$ 5 million.")],
            "regra": P("Antes de aplicar um múltiplo de outro país, ajuste a base: mesma norma, mesmo tratamento de aluguel e dívida.", "Before applying another country's multiple, adjust the basis: same standard, same treatment of rent and debt."),
        },
        {
            "quem": "fox",
            "pergunta": [P("O estoque de café da rede americana usa **UEPS (LIFO)**: o último que entra é o primeiro que sai. Pelas regras em vigor em 2026, isso é permitido…", "The US chain's coffee inventory uses **LIFO**: last in, first out. Under the rules in force in 2026, this is allowed…")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("No US GAAP, mas não no IFRS nem no CPC", "Under US GAAP, but not under IFRS or CPC", True,
                   "Isso. Por isso, com preços subindo, o lucro e o estoque da rede americana não se comparam direto com os de uma empresa em IFRS.", "Right. That's why, with rising prices, the US chain's profit and inventory don't compare directly with an IFRS company's."),
                op("Nas duas normas", "Under both standards", False, "O IFRS (e o CPC) proíbem o UEPS.", "IFRS (and CPC) prohibit LIFO."),
                op("Em nenhuma das duas", "Under neither", False, "O US GAAP ainda permite.", "US GAAP still allows it.")]},
            "pistas": [P("O IFRS aceita PEPS (FIFO) e custo médio.", "IFRS accepts FIFO and weighted average."),
                       P("O US GAAP tem uma opção a mais.", "US GAAP has one more option."),
                       P("Exemplo resolvido: UEPS é permitido no US GAAP e proibido no IFRS e no CPC.", "Worked example: LIFO is allowed under US GAAP and prohibited under IFRS and CPC.")],
            "regra": P("Regras contábeis mudam: anote no modelo qual norma e qual data você usou, e revise antes de cada comitê.", "Accounting rules change: note in the model which standard and which date you used, and review before each committee."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("O comitê pergunta: por que o memorando do Meridian Expansion traz uma linha “normas e regras consultadas em dez/2026”?", "The committee asks: why does the Meridian Expansion memo carry a line “standards and rules consulted in Dec/2026”?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("Porque normas e impostos mudam; datar as regras mostra o que valia quando o modelo foi feito e o que precisa ser revisto", "Because standards and taxes change; dating the rules shows what applied when the model was built and what needs reviewing", True,
               "Isso. Regra sem data envelhece em silêncio.", "Right. An undated rule ages silently."),
            op("Por enfeite", "For decoration", False, "É uma informação de auditoria importante.", "It's important audit information."),
            op("Porque o comitê não confia na Fox e precisa saber em que dia ela trabalhou em cada parte do modelo", "Because the committee doesn't trust Fox and needs to know which day each part of the model was worked on", False, "Não é desconfiança: é rastreabilidade.", "It's not distrust: it's traceability.")]},
        "pistas": [P("Uma regra de 2026 vale em 2030?", "Does a 2026 rule hold in 2030?"),
                   P("Quem revisar o modelo depois precisa saber o que conferir.", "Whoever reviews the model later needs to know what to check."),
                   P("Exemplo resolvido: datar normas e impostos deixa claro o que conferir na próxima revisão.", "Worked example: dating standards and taxes makes clear what to check at the next review.")],
        "regra": P("Toda regra de jurisdição no modelo tem fonte e data. Sem data, ninguém sabe se ainda vale.", "Every jurisdiction rule in the model has a source and a date. Without a date, no one knows whether it still applies."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Com arrendamentos, o EBITDA em IFRS 16 tende a ser…", "With leases, IFRS 16 EBITDA tends to be…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Maior que no US GAAP operacional", "Higher than under US GAAP operating", True, "Isso: o aluguel sai do EBITDA.", "Right: rent leaves EBITDA."),
                     op("Menor", "Lower", False, "É o contrário: o aluguel vira depreciação e juros.", "The opposite: rent becomes depreciation and interest.")]}}],
    "diario": P("CPC ≈ IFRS no Brasil; US GAAP nos EUA. Arrendamento: IFRS 16 tira o aluguel do EBITDA; US GAAP operacional deixa dentro. UEPS só no US GAAP. Ajuste a base antes de aplicar múltiplos e date as regras usadas (referência dez/2026). Exercícios iniciados a partir de 1/1/2027: IFRS 18/CPC 51, com a DRE em categorias.",
                "CPC ≈ IFRS in Brazil; US GAAP in the US. Leases: IFRS 16 takes rent out of EBITDA; US GAAP operating keeps it in. LIFO only under US GAAP. Adjust the basis before applying multiples and date the rules used (reference Dec/2026). Years starting on or after 1 Jan 2027: IFRS 18/CPC 51, with the income statement in categories."),
}

# ===================================================================================================
# MUNDO 19 · MODEL AUDIT
# ===================================================================================================
SINAL = cats(("b", "Bom sinal", "Good sign"), ("a", "Alerta", "Warning"))
VP_CERTO = 100000 / 1.15

auditoria = {
    "id": "o-auditor-de-modelos", "mundo": "19", "quem": "vera",
    "titulo": P("O auditor de modelos", "The model auditor"),
    "seo": {"slug": "auditoria-de-modelo-financeiro",
            "titulo": P("Auditoria de modelo financeiro", "Financial model audit"),
            "descricao": P("Aprenda a auditar um modelo financeiro: números digitados no meio de fórmulas, checagens, rastreio de fontes e o truque da diferença divisível por 9.",
                           "Learn to audit a financial model: numbers typed inside formulas, checks, source tracing and the trick of a difference divisible by 9.")},
    "abertura": P("A Sala de Auditoria tem lupas penduradas, lâmpadas fortes e uma placa: “Confie, mas confira”. A Vera põe na mesa um modelo de outro analista: “Antes do comitê, alguém que não fez o modelo precisa tentar quebrá-lo. Hoje esse alguém é você”.",
                  "The Audit Room has magnifiers hanging, bright lamps and a sign: “Trust, but verify”. Vera puts another analyst's model on the table: “Before the committee, someone who didn't build the model has to try to break it. Today that someone is you”."),
    "licao": {
        "ideia": [P("Auditar um modelo é procurar o que **não deveria estar ali**: números digitados no meio de fórmulas, fórmulas que mudam no meio de uma linha, links para arquivos esquecidos, checagens desligadas, premissas sem fonte.",
                    "Auditing a model is looking for what **shouldn't be there**: numbers typed inside formulas, formulas that change halfway along a row, links to forgotten files, switched-off checks, assumptions without a source."),
                  P("Um truque antigo: quando dois totais diferem por um valor **divisível por 9**, é comum que dois dígitos tenham sido **trocados de lugar** na digitação (25.000 digitado como 52.000) ou que haja **um zero a mais ou a menos** (3.000 digitado como 30.000).",
                    "An old trick: when two totals differ by an amount **divisible by 9**, it's common that two digits were **swapped** when typing (25,000 typed as 52,000) or that there's **one zero too many or too few** (3,000 typed as 30,000).")],
        "termos": [
            termo("Hardcode", "Hardcode", "Número digitado direto dentro de uma fórmula, em vez de vir de uma célula de entrada.", "A number typed straight into a formula, instead of coming from an input cell.",
                  "Escrever o preço na etiqueta à mão em vez de puxar do sistema: quando o preço muda, a etiqueta fica velha.", "Writing the price on the label by hand instead of pulling it from the system: when the price changes, the label goes stale."),
            termo("Rastrear precedentes", "Trace precedents", "Seguir de onde vêm os números que uma fórmula usa.", "Following where the numbers a formula uses come from."),
            termo("Transposição", "Transposition", "Troca de dois dígitos na digitação; a diferença resultante é divisível por 9.", "Swapping two digits when typing; the resulting difference is divisible by 9."),
        ],
        "exemplo": {
            "contexto": P("O total da DRE dá **R$ 27.000** a mais que o do relatório do banco.", "The income statement total comes out **R$ 27,000** above the bank report's."),
            "passos": [P("27.000 ÷ 9 = 3.000: a diferença é divisível por 9.", "27,000 ÷ 9 = 3,000: the difference is divisible by 9."),
                       P("Suspeita: dígitos trocados ou um zero a mais. O total está a mais, então procure um número digitado maior: 25.000 como 52.000, 14.000 como 41.000 ou 3.000 como 30.000.", "Suspicion: swapped digits or an extra zero. The total is too high, so look for a number typed too big: 25,000 as 52,000, 14,000 as 41,000 or 3,000 as 30,000."),
                       P("Achou? Corrija na fonte e veja a checagem zerar.", "Found it? Fix it at the source and watch the check go to zero.")],
            "conclusao": P("Auditoria é método: checagens, rastreio e hipóteses, não sorte.", "Auditing is method: checks, tracing and hypotheses, not luck."),
        },
        "confira": {
            "pergunta": P("Qual destes é um alerta numa auditoria?", "Which of these is a warning in an audit?"),
            "opcoes": [op("=B3/(1+0,18), com a taxa digitada dentro", "=B3/(1+0.18), with the rate typed inside", True, "Isso: se a taxa de entrada mudar, essa fórmula não acompanha.", "Right: if the input rate changes, this formula won't follow."),
                       op("=B3/(1+B2), puxando a taxa da entrada", "=B3/(1+B2), pulling the rate from the input", False, "Essa é a forma certa.", "That's the right way."),
                       op("Uma aba de checagens com tudo zerado", "A checks tab with everything at zero", False, "Isso é bom sinal.", "That's a good sign.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("Primeira passada no modelo de outro analista. O que é **bom sinal** e o que é **alerta**?", "First pass over another analyst's model. What is a **good sign** and what is a **warning**?")],
            "bancada": {"tipo": "classificar", "titulo": P("Primeira passada da auditoria", "Audit first pass"), "categorias": SINAL, "itens": [
                {"texto": P("Aba de **premissas** com fonte e data em cada linha", "An **assumptions** tab with source and date on every row"), "certa": "b", "fb": P("Rastreável: dá para conferir cada número.", "Traceable: every number can be checked.")},
                {"texto": P("Fórmula da coluna do ano 3 **diferente** das colunas vizinhas", "The year-3 column formula **differs** from its neighbours"), "certa": "a", "fb": P("Fórmula que muda no meio da linha costuma ser ajuste manual esquecido.", "A formula that changes mid-row is often a forgotten manual tweak.")},
                {"texto": P("**Link** para um arquivo “modelo_v3_FINAL2.xlsx” de outra pasta", "A **link** to a “model_v3_FINAL2.xlsx” file in another folder"), "certa": "a", "fb": P("Link externo quebra ou traz número velho sem avisar.", "An external link breaks or brings stale numbers without warning.")},
                {"texto": P("**Checagens** de balanço e de caixa todas em zero", "Balance sheet and cash **checks** all at zero"), "certa": "b", "fb": P("O modelo se confere sozinho.", "The model checks itself.")},
                {"texto": P("Checagem do balanço **apagada** “porque ficava vermelha”", "Balance sheet check **deleted** “because it kept going red”"), "certa": "a", "fb": P("Apagar o alarme não apaga o incêndio.", "Deleting the alarm doesn't put out the fire.")},
            ]},
            "resposta": {"tipo": "meta"},
            "pistas": [P("O que ajuda alguém de fora a conferir o modelo?", "What helps an outsider check the model?"),
                       P("O que pode esconder um erro ou trazer número velho?", "What can hide an error or bring stale numbers?"),
                       P("Exemplo resolvido: premissas com fonte e checagens zeradas = bom; fórmula diferente na linha, link externo e checagem apagada = alerta.", "Worked example: sourced assumptions and zeroed checks = good; odd formula in the row, external link and deleted check = warning.")],
            "regra": P("Primeira passada da auditoria: premissas com fonte, fórmulas consistentes nas linhas, nenhum link externo, checagens vivas e zeradas.", "Audit first pass: sourced assumptions, consistent formulas along rows, no external links, live checks at zero."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Mudei a taxa do comitê de 18% para **15%** e o valor presente **não mexeu**. A planilha travou?", "I changed the committee's rate from 18% to **15%** and the present value **didn't move**. Has the spreadsheet frozen?")],
            "bancada": {"tipo": "planilha", "titulo": P("Valor presente do primeiro ano, Praça Aurora", "Praça Aurora first-year present value"),
                        "instrucao": P("Selecione a célula com o número digitado dentro da fórmula e confirme.", "Select the cell with the number typed inside the formula and confirm."),
                        "mostrarFormulas": True,
                        "celulas": [cel("B2", "Taxa do comitê", "Committee rate", 0.15, fmt="pct"), cel("B3", "Fluxo do ano 1", "Year-1 flow", 100000),
                                    cel("B4", "Valor presente do ano 1", "Year-1 present value", formula="=B3/(1+0.18)"),
                                    cel("B5", "Fator de desconto usado", "Discount factor used", formula="=B3/B4", fmt="num"),
                                    cel("B6", "Checagem: fator − (1 + taxa)", "Check: factor − (1 + rate)", formula="=B5-(1+B2)", check=True, fmt="num")],
                        "meta": {"tipo": "clicar", "certa": "B4", "fbs": {
                            "B5": P("Essa só divide fluxo por valor presente; ela mostra o problema, não causa.", "This only divides flow by present value; it shows the problem, it doesn't cause it."),
                            "B6": P("A checagem está certa: é ela que acende.", "The check is right: it's what lights up."),
                            "B2": P("A entrada está certa: 15%.", "The input is right: 15%."),
                            "B3": P("O fluxo é uma entrada: está certo.", "The flow is an input: it's right.")}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Ligue “Mostrar fórmulas” e procure um número dentro de uma fórmula.", "Turn on “Show formulas” and look for a number inside a formula."),
                       P("Qual fórmula deveria usar B2 e não usa?", "Which formula should use B2 and doesn't?"),
                       P("Exemplo resolvido: B4 usa 0,18 digitado. O certo é =B3/(1+B2).", "Worked example: B4 uses a typed 0.18. It should be =B3/(1+B2).")],
            "concluir": P("Com =B3/(1+B2), o valor presente passa a R$ 86.957 e a checagem zera.", "With =B3/(1+B2), the present value becomes R$ 86,957 and the check goes to zero."),
            "regra": P("Número de premissa nunca vai digitado dentro de fórmula. Ele mora numa célula de entrada, e a fórmula aponta para ela.", "An assumption's number is never typed inside a formula. It lives in an input cell, and the formula points to it."),
        },
        {
            "quem": "fox",
            "pergunta": [P("Com a fórmula corrigida, =B3/(1+B2), qual o **valor presente** do fluxo de R$ 100 mil a 15%?", "With the formula fixed, =B3/(1+B2), what is the **present value** of the R$ 100k flow at 15%?")],
            "resposta": num(VP_CERTO, 1, [(100000 / 1.18, 1, "Esse ainda usa os 18% digitados.", "That still uses the typed 18%."),
                                          (85000, 1, "Descontar não é tirar 15%: é dividir por 1,15.", "Discounting isn't taking 15% off: it's dividing by 1.15.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Valor presente = fluxo ÷ (1 + taxa).", "Present value = flow ÷ (1 + rate)."),
                       P("100.000 ÷ 1,15.", "100,000 ÷ 1.15."),
                       P("Exemplo resolvido: ≈ R$ 86.957.", "Worked example: ≈ R$ 86,957.")],
            "regra": P("Depois de corrigir, confira: a checagem zerou e o número mudou na direção esperada?", "After fixing, verify: did the check go to zero and did the number move in the expected direction?"),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Na revisão final, o total de receita do modelo dá **R$ 27.000** a mais que o relatório do banco. Qual a hipótese mais provável para começar?", "In the final review, the model's revenue total comes out **R$ 27,000** above the bank report. What's the most likely hypothesis to start with?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("Dígitos trocados na digitação: a diferença é divisível por 9", "Swapped digits when typing: the difference is divisible by 9", True,
               "Isso. 27.000 ÷ 9 = 3.000. O modelo está a mais: procure 25.000 digitado como 52.000, ou 14.000 como 41.000. Um zero a mais (3.000 como 30.000) dá a mesma diferença.", "Right. 27,000 ÷ 9 = 3,000. The model is too high: look for 25,000 typed as 52,000, or 14,000 as 41,000. An extra zero (3,000 as 30,000) gives the same difference."),
            op("Fraude", "Fraud", False, "Comece pela hipótese mais simples e comum; o método diz onde olhar.", "Start with the simplest, most common hypothesis; the method says where to look."),
            op("Arredondamento: o balanço soma muitos valores com centavos", "Rounding: the balance sheet adds up many values with cents", False, "Arredondamento não dá R$ 27 mil.", "Rounding doesn't make R$ 27k.")]},
        "pistas": [P("27.000 é divisível por algum número especial?", "Is 27,000 divisible by any special number?"),
                   P("Trocar dois dígitos sempre gera uma diferença múltipla de 9; um zero a mais ou a menos também.", "Swapping two digits always creates a difference that's a multiple of 9; so does one zero too many or too few."),
                   P("Exemplo resolvido: 52.000 − 25.000 = 27.000 = 9 × 3.000.", "Worked example: 52,000 − 25,000 = 27,000 = 9 × 3,000.")],
        "regra": P("Diferença divisível por 9 sugere dígitos trocados ou um zero a mais ou a menos. Diferença igual a um lançamento sugere item duplicado ou esquecido.", "A difference divisible by 9 suggests swapped digits or one zero too many or too few. A difference equal to one entry suggests a duplicated or missing item."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Taxa digitada dentro de uma fórmula é…", "A rate typed inside a formula is…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Um alerta: a fórmula não acompanha a entrada", "A warning: the formula doesn't follow the input", True, "Isso.", "Right."),
                     op("Uma forma de deixar o modelo mais rápido e fácil de ler", "A way to make the model faster and easier to read", False, "Rápido para errar.", "Fast at being wrong.")]}}],
    "diario": P("Auditar: premissas com fonte e data, fórmulas iguais ao longo da linha, nada de número digitado dentro de fórmula, nada de link externo, checagens vivas. Diferença divisível por 9 → dígitos trocados ou um zero a mais ou a menos.",
                "Auditing: sourced, dated assumptions, consistent formulas along the row, no numbers typed inside formulas, no external links, live checks. Difference divisible by 9 → swapped digits or one zero too many or too few."),
}

# ---------------------------------------------------------------------------------------------------
circular = {
    "id": "o-laco-dos-juros", "mundo": "19", "quem": "fox",
    "titulo": P("O laço dos juros", "The interest loop"),
    "seo": {"slug": "referencia-circular-em-planilhas-juros",
            "titulo": P("Referência circular em planilhas: juros", "Circular references in spreadsheets: interest"),
            "descricao": P("Entenda por que juros sobre o saldo médio de caixa criam referência circular na planilha e como quebrar o laço sem esconder o problema.",
                           "Understand why interest on the average cash balance creates a circular reference in the spreadsheet and how to break the loop without hiding the problem.")},
    "abertura": P("No canto da Sala de Auditoria há um desenho de uma cobra mordendo o próprio rabo. A Fox explica: “É o que acontece quando os juros dependem do caixa e o caixa depende dos juros. A planilha corre em círculo, e às vezes ninguém percebe”.",
                  "In the corner of the Audit Room there's a drawing of a snake biting its own tail. Fox explains: “That's what happens when interest depends on cash and cash depends on interest. The spreadsheet runs in a circle, and sometimes nobody notices”."),
    "licao": {
        "ideia": [P("Uma **referência circular** acontece quando uma fórmula depende, direta ou indiretamente, dela mesma. Em finanças, o caso clássico: **juros sobre o saldo médio** da dívida ou do caixa, quando o saldo final depende dos próprios juros.",
                    "A **circular reference** happens when a formula depends, directly or indirectly, on itself. In finance, the classic case: **interest on the average balance** of debt or cash, when the closing balance depends on the interest itself."),
                  P("Ligar o “cálculo iterativo” resolve a conta, mas esconde outros erros e pode deixar o modelo instável. Prefira **quebrar o laço**: juros sobre o **saldo de abertura**, ou uma amortização definida antes, ou um interruptor visível que zera os juros para conferir.",
                    "Turning on “iterative calculation” solves the sum, but hides other errors and can make the model unstable. Prefer to **break the loop**: interest on the **opening balance**, or an amortisation set beforehand, or a visible switch that zeroes interest to check.")],
        "termos": [
            termo("Referência circular", "Circular reference", "Fórmula que depende do próprio resultado, por um caminho de células.", "A formula that depends on its own result, through a path of cells.",
                  "Só posso sair quando você chegar, e você só chega quando eu sair.", "I can only leave when you arrive, and you only arrive when I leave."),
            termo("Saldo de abertura", "Opening balance", "O saldo no começo do período, que já é conhecido.", "The balance at the start of the period, already known."),
            termo("Cálculo iterativo", "Iterative calculation", "Opção da planilha que repete a conta até o resultado parar de mudar.", "A spreadsheet option that repeats the calculation until the result stops changing."),
        ],
        "exemplo": {
            "contexto": P("Dívida de **R$ 100 mil** no começo do ano, taxa de **12%**.", "Debt of **R$ 100k** at the start of the year, rate **12%**."),
            "passos": [P("Juros sobre a abertura: 100.000 × 12% = **R$ 12.000**. Sem laço.", "Interest on the opening balance: 100,000 × 12% = **R$ 12,000**. No loop."),
                       P("Juros sobre o saldo médio, quando o saldo final depende do caixa, que depende dos juros: laço.", "Interest on the average balance, when the closing balance depends on cash, which depends on interest: loop."),
                       P("A diferença costuma ser pequena; a clareza do modelo, grande.", "The difference is usually small; the model's clarity, large.")],
            "conclusao": P("Um laço consciente e documentado é melhor que um laço escondido; um modelo sem laço é melhor ainda.", "A conscious, documented loop beats a hidden one; a model with no loop is better still."),
        },
        "confira": {
            "pergunta": P("O que cria uma referência circular?", "What creates a circular reference?"),
            "opcoes": [op("Juros que dependem do saldo final, que depende dos juros", "Interest that depends on the closing balance, which depends on interest", True, "Isso: o laço.", "Right: the loop."),
                       op("Juros sobre o saldo de abertura", "Interest on the opening balance", False, "O saldo de abertura já é conhecido: não há laço.", "The opening balance is already known: no loop."),
                       op("Uma soma de várias células", "A sum of several cells", False, "Somar não cria laço, a não ser que a soma inclua a própria célula.", "Summing doesn't create a loop, unless the sum includes its own cell.")],
        },
    },
    "etapas": [
        {
            "quem": "tino",
            "pergunta": [P("Montei os juros da dívida assim e a planilha avisou de “referência circular”. Onde está o laço?", "I set up the debt interest like this and the spreadsheet warned of a “circular reference”. Where's the loop?")],
            "dados": {"legenda": P("Fórmulas do Tino · aba Dívida", "Tino's formulas · Debt tab"),
                      "colunas": [P("célula", "cell"), P("conta", "line"), P("fórmula", "formula")],
                      "linhas": [["B2", P("dívida no início", "opening debt"), "100000"], ["B3", P("taxa", "rate"), "12%"],
                                 ["B4", P("juros", "interest"), "=B3*(B2+B6)/2"], ["B5", P("amortização (todo o caixa que sobra)", "repayment (all spare cash)"), "=60000-B4"],
                                 ["B6", P("dívida no fim", "closing debt"), "=B2-B5"]]},
            "resposta": {"tipo": "escolha", "opcoes": [
                op("B4 usa B6, B6 usa B5 e B5 usa B4: os juros dependem deles mesmos", "B4 uses B6, B6 uses B5 and B5 uses B4: interest depends on itself", True,
                   "Isso. Os juros usam o saldo médio; o saldo final depende da amortização, que depende dos juros.", "Right. Interest uses the average balance; the closing balance depends on repayment, which depends on interest."),
                op("Em B2: o número 100000 está digitado", "In B2: the number 100000 is typed", False, "B2 é uma entrada; digitar ali está certo.", "B2 is an input; typing there is right."),
                op("Em B3: a taxa deveria ser 0,12, e com 0,01 o Excel não consegue terminar a conta", "In B3: the rate should be 0.12, and with 0.01 Excel can't finish the calculation", False, "12% e 0,12 são o mesmo número.", "12% and 0.12 are the same number.")]},
            "pistas": [P("Siga as setas: de onde B4 puxa? De onde essas puxam?", "Follow the arrows: where does B4 pull from? Where do those pull from?"),
                       P("B4 → B6 → B5 → …", "B4 → B6 → B5 → …"),
                       P("Exemplo resolvido: B4 → B6 → B5 → B4. Um círculo.", "Worked example: B4 → B6 → B5 → B4. A circle.")],
            "regra": P("Para achar um laço, rastreie os precedentes até voltar à célula de partida.", "To find a loop, trace precedents until you return to the starting cell."),
        },
        {
            "quem": "fox",
            "pergunta": [P("Para quebrar o laço, a Fox calcula os juros sobre o **saldo de abertura**: R$ 100 mil a 12%. Quanto dão os **juros**?", "To break the loop, Fox calculates interest on the **opening balance**: R$ 100k at 12%. What is the **interest**?")],
            "resposta": num(12000, 0.5, [(1200, 0.5, "12% de 100 mil são 12 mil.", "12% of 100k is 12k."),
                                         (112000, 0.5, "Esse é o saldo com juros. Os juros são só a parte de cima.", "That's the balance with interest. Interest is just the top part.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Juros = saldo de abertura × taxa.", "Interest = opening balance × rate."),
                       P("100.000 × 0,12.", "100,000 × 0.12."),
                       P("Exemplo resolvido: R$ 12.000. Sem laço: o saldo de abertura já é conhecido.", "Worked example: R$ 12,000. No loop: the opening balance is already known.")],
            "regra": P("Juros sobre o saldo de abertura quebram o laço. Se o comitê pedir saldo médio, documente e deixe um interruptor visível.", "Interest on the opening balance breaks the loop. If the committee asks for the average balance, document it and leave a visible switch."),
        },
        {
            "quem": "vera",
            "pergunta": [P("O Tino quer só ligar o “cálculo iterativo” e seguir em frente. O que você aconselha?", "Tino just wants to turn on “iterative calculation” and move on. What do you advise?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Evitar: o iterativo esconde novos laços que surgirem por engano; se o laço for mesmo necessário, deixe-o documentado e com um interruptor que zera os juros", "Avoid it: iterative mode hides new loops created by mistake; if the loop is truly needed, keep it documented with a switch that zeroes interest", True,
                   "Isso. Com o iterativo ligado, a planilha para de avisar de qualquer laço, inclusive os acidentais.", "Right. With iterative mode on, the spreadsheet stops warning about any loop, including accidental ones."),
                op("Ligar e esquecer: o iterativo existe para isso, sempre chega ao valor certo e ainda poupa o trabalho de procurar onde os laços começam", "Turn it on and forget it: that's what iterative mode is for, it always reaches the right value and saves you hunting for where loops begin", False, "O próximo laço acidental passa sem aviso.", "The next accidental loop goes by without warning."),
                op("Apagar a fórmula dos juros", "Delete the interest formula", False, "Os juros existem; apagar só esconde a despesa.", "Interest exists; deleting it only hides the expense.")]},
            "pistas": [P("O que a planilha deixa de avisar quando o iterativo está ligado?", "What does the spreadsheet stop warning about when iterative mode is on?"),
                       P("Um laço acidental pode dar número errado sem nenhum aviso.", "An accidental loop can give a wrong number with no warning."),
                       P("Exemplo resolvido: juros sobre a abertura ou um interruptor “juros sobre saldo médio: sim/não”, documentado na aba de premissas.", "Worked example: interest on the opening balance or a switch “interest on average balance: yes/no”, documented on the assumptions tab.")],
            "regra": P("Prefira modelos sem laço. Laço necessário: documentado, com interruptor, e conferido com o interruptor desligado.", "Prefer models without loops. A necessary loop: documented, with a switch, and checked with the switch off."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Outro caso: dívida de **R$ 200 mil** no início do ano, **amortização fixa de R$ 50 mil** no contrato, taxa de **10%**. O comitê pede juros sobre o **saldo médio**. Quanto dão, e há laço?", "Another case: debt of **R$ 200k** at the start of the year, a **fixed R$ 50k repayment** in the contract, rate **10%**. The committee asks for interest on the **average balance**. What is it, and is there a loop?")],
        "resposta": num(17500, 0.5, [(20000, 0.5, "Esse é sobre a abertura. O comitê pediu o saldo médio.", "That's on the opening balance. The committee asked for the average."),
                                     (15000, 0.5, "Esse é sobre o saldo final. Use a média entre abertura e fim.", "That's on the closing balance. Use the average of opening and closing.")], casas=0, unidade=("R$", "R$"),
                     pergunta=("Quanto dão os **juros sobre o saldo médio**? (Como a amortização é fixa no contrato, o saldo final não depende dos juros: não há laço.)", "What is **interest on the average balance**? (Since the repayment is fixed in the contract, the closing balance doesn't depend on interest: there's no loop.)")),
        "pistas": [P("Saldo final = 200.000 − 50.000.", "Closing balance = 200,000 − 50,000."),
                   P("Saldo médio = (200.000 + 150.000) ÷ 2; juros = média × 10%.", "Average balance = (200,000 + 150,000) ÷ 2; interest = average × 10%."),
                   P("Exemplo resolvido: média 175.000 × 10% = R$ 17.500. Sem laço, porque a amortização não depende dos juros.", "Worked example: average 175,000 × 10% = R$ 17,500. No loop, because repayment doesn't depend on interest.")],
        "regra": P("Saldo médio só cria laço quando o saldo final depende dos juros. Com amortização definida antes, a conta é direta.", "An average balance only creates a loop when the closing balance depends on interest. With repayment set beforehand, the calculation is direct."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Juros sobre o saldo de abertura criam referência circular?", "Does interest on the opening balance create a circular reference?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Não: o saldo de abertura já é conhecido", "No: the opening balance is already known", True, "Isso.", "Right."),
                     op("Sim: juros sempre criam um laço no modelo", "Yes: interest always creates a loop in the model", False, "O laço aparece com o saldo final, quando ele depende dos juros.", "The loop comes with the closing balance, when it depends on interest.")]}}],
    "diario": P("Referência circular: uma fórmula que depende de si mesma (juros ↔ saldo final). Quebre o laço com juros sobre a abertura ou amortização definida antes. Iterativo esconde laços acidentais; se precisar de laço, documente e ponha um interruptor.",
                "Circular reference: a formula that depends on itself (interest ↔ closing balance). Break the loop with interest on the opening balance or repayment set beforehand. Iterative mode hides accidental loops; if a loop is needed, document it and add a switch."),
}

MUNDOS = [
    {"numero": "18", "nome": "Global", "tema": P("Moedas, normas e jurisdições", "Currencies, standards and jurisdictions"),
     "resumo": P("Comparar projetos em reais e dólares, separar idioma de jurisdição e ajustar normas antes de comparar.", "Compare projects in reais and dollars, separate language from jurisdiction and adjust for standards before comparing."),
     "missoes": ["idioma-nao-e-pais", "duas-normas-um-negocio"]},
    {"numero": "19", "nome": "Audit", "tema": P("Auditoria, checagens e referências circulares", "Audit, checks and circular references"),
     "resumo": P("Auditar o modelo de outra pessoa, achar números digitados em fórmulas e quebrar laços de juros.", "Audit someone else's model, find numbers typed into formulas and break interest loops."),
     "missoes": ["o-auditor-de-modelos", "o-laco-dos-juros"]},
]
MISSOES = [moeda, normas, auditoria, circular]
