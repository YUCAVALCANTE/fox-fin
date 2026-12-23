"""Fox.fin · missões dos mundos 16 (Scenarios) e 17 (Risk).

Mesmo formato das missões de gerar_missoes.py. Empresas e números são fictícios, para ensinar.
"""
from base_missoes import P, op, termo, cel, num

A4 = sum(1 / 1.12 ** t for t in range(1, 5))          # fator de anuidade: 4 anos a 12%
V = lambda f: f * A4 - 300000                           # VPL da Praça Aurora com fluxo anual f
V_ADV, V_OT, V_BASE = V(85000), V(110000), V(100000)
POND = 0.5 * V_BASE + 0.25 * V_OT + 0.25 * V_ADV
assert abs(V_ADV + 41825.3) < 0.1 and abs(POND + 61.75) < 0.01
assert -2000 <= 61500 * 1.6 * A4 - 300000 <= 0 and 61731 * 1.6 * A4 - 300000 <= 0 and 61300 * 1.6 * A4 - 300000 < -2000
QUEDA_ZERA = V_BASE / (100000 * A4) * 100
assert 1.22 < QUEDA_ZERA < 1.24
V_T10 = V(90000)

# ===================================================================================================
# MUNDO 16 · SCENARIOS
# ===================================================================================================
cenarios = {
    "id": "base-otimista-e-adverso", "mundo": "16", "quem": "fox",
    "titulo": P("Base, otimista e adverso", "Base, upside and downside"),
    "seo": {"slug": "cenarios-base-otimista-e-pessimista",
            "titulo": P("Cenários: base, otimista e adverso", "Scenarios: base, upside and downside"),
            "descricao": P("Aprenda a montar cenários coerentes num modelo financeiro, achar o ponto de virada de uma premissa e ponderar cenários sem esconder o risco.",
                           "Learn to build coherent scenarios in a financial model, find an assumption's tipping point and weight scenarios without hiding the risk.")},
    "abertura": P("O último andar do Instituto Meridian é o da defesa. Na Sala de Cenários, três maquetes da Praça Aurora estão lado a lado: uma cheia de gente, uma normal e uma quase vazia. A Fox gira as três: “O comitê nunca pergunta só quanto dá. Pergunta quanto dá se der errado”.",
                  "The Meridian Institute's top floor is the defence floor. In the Scenarios Room, three models of Praça Aurora stand side by side: one packed, one normal and one almost empty. Fox turns all three: “The committee never only asks how much it makes. It asks how much it makes if things go wrong”."),
    "licao": {
        "ideia": [P("Um **cenário** é um conjunto coerente de premissas que contam a mesma história: num cenário **adverso**, por exemplo, há menos visitantes, tíquete menor e talvez prazos de recebimento maiores, tudo junto. O trio clássico é **base, otimista e adverso**.",
                    "A **scenario** is a coherent set of assumptions telling the same story: in a **downside** scenario, for example, there are fewer visitors, a smaller ticket and maybe longer receivable terms, all together. The classic trio is **base, upside and downside**."),
                  P("Além dos cenários, vale achar o **ponto de virada**: quanto uma premissa pode piorar antes de o VPL zerar. Quando o ponto de virada está perto do caso base, a decisão é frágil.",
                    "Beyond scenarios, it pays to find the **tipping point**: how far an assumption can worsen before NPV hits zero. When the tipping point is close to the base case, the decision is fragile.")],
        "termos": [
            termo("Cenário", "Scenario", "Conjunto de premissas coerentes entre si, com uma história por trás.", "A set of mutually consistent assumptions, with a story behind them.",
                  "Planejar a viagem para sol, chuva e greve no aeroporto.", "Planning the trip for sun, rain and an airport strike."),
            termo("Ponto de virada", "Tipping point (break-even)", "Valor de uma premissa em que o resultado muda de sinal (o VPL zera).", "The value of an assumption at which the result changes sign (NPV hits zero).",
                  "Quantos alunos a mais a escola de natação precisa para não ter prejuízo.", "How many more students the swimming school needs to avoid a loss."),
            termo("Valor esperado", "Expected value", "Média dos resultados dos cenários, pesada pela probabilidade de cada um.", "The average of the scenarios' results, weighted by each one's probability.",
                  "A nota média esperada pensando nas chances de cada prova ir bem ou mal.", "The expected average grade considering each exam's chance of going well or badly."),
        ],
        "exemplo": {
            "contexto": P("Um quiosque tem VPL de **R$ 20 mil** no base, **R$ 60 mil** no otimista e **−R$ 50 mil** no adverso, com chances de **50%, 20% e 30%**.", "A kiosk has NPV of **R$ 20k** in the base, **R$ 60k** in the upside and **−R$ 50k** in the downside, with chances of **50%, 20% and 30%**."),
            "passos": [P("Valor esperado = 0,5 × 20 + 0,2 × 60 + 0,3 × (−50) = 10 + 12 − 15 = **R$ 7 mil**.", "Expected value = 0.5 × 20 + 0.2 × 60 + 0.3 × (−50) = 10 + 12 − 15 = **R$ 7k**."),
                       P("Mas há **30% de chance** de perder R$ 50 mil.", "But there's a **30% chance** of losing R$ 50k."),
                       P("O comitê precisa ver as duas coisas: a média e a perda possível.", "The committee needs to see both: the average and the possible loss.")],
            "conclusao": P("Um número só esconde a forma do risco. Mostre os cenários, não só a média.", "A single number hides the shape of the risk. Show the scenarios, not just the average."),
        },
        "confira": {
            "pergunta": P("Qual destes é um cenário adverso coerente para uma praça de alimentação?", "Which of these is a coherent downside scenario for a food court?"),
            "opcoes": [op("Menos visitantes e tíquete menor, numa recessão", "Fewer visitors and a smaller ticket, in a recession", True, "Isso: as premissas contam a mesma história.", "Right: the assumptions tell the same story."),
                       op("Menos visitantes e tíquete bem maior", "Fewer visitors and a much bigger ticket", False, "Numa crise, o tíquete raramente sobe junto com a queda de visitantes.", "In a downturn, the ticket rarely rises alongside falling visitors."),
                       op("Tudo 10% pior, sem história", "Everything 10% worse, with no story", False, "Isso é um choque mecânico, não um cenário. Pode até ser útil, mas não explica nada.", "That's a mechanical shock, not a scenario. It can be useful, but it explains nothing.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("A Praça Aurora investe **R$ 300 mil** e, no base, gera **R$ 100 mil por ano** por 4 anos, a 12% (VPL de R$ 3.735). No **adverso**, o fluxo cai para **R$ 85 mil por ano**. Qual o **VPL adverso**? (O fator de anuidade de 4 anos a 12% é 3,0373.)",
                           "Praça Aurora invests **R$ 300k** and, in the base, generates **R$ 100k a year** for 4 years, at 12% (NPV R$ 3,735). In the **downside**, the flow falls to **R$ 85k a year**. What is the **downside NPV**? (The 4-year annuity factor at 12% is 3.0373.)")],
            "resposta": num(V_ADV, 5, [(85000 * 4 - 300000, 5, "Assim você somou sem descontar. Use o fator de anuidade.", "That adds without discounting. Use the annuity factor."),
                                       (V_BASE * 0.85, 5, "O VPL não cai 15%: o investimento não diminui.", "NPV doesn't fall 15%: the investment doesn't shrink.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("VPL = fluxo × fator de anuidade − investimento.", "NPV = flow × annuity factor − investment."),
                       P("85.000 × 3,0373 − 300.000.", "85,000 × 3.0373 − 300,000."),
                       P("Exemplo resolvido: 85.000 × 3,0373 ≈ 258.175; − 300.000 ≈ −R$ 41.825.", "Worked example: 85,000 × 3.0373 ≈ 258,175; − 300,000 ≈ −R$ 41,825.")],
            "regra": P("Um fluxo 15% menor derruba o VPL muito mais que 15%, porque o investimento continua inteiro.", "A 15% smaller flow knocks NPV down much more than 15%, because the investment stays whole."),
        },
        {
            "quem": "tino",
            "pergunta": [P("O VPL base é positivo, então está aprovado. Por que perder tempo com o resto?", "Base NPV is positive, so it's approved. Why waste time on the rest?")],
            "previsao": {"pergunta": P("Quanto os pedidos por ano podem cair antes de o VPL zerar?", "How far can orders per year fall before NPV hits zero?"),
                         "opcoes": [P("Uns 15%", "About 15%"), P("Uns 5%", "About 5%"), P("Pouco mais de 1%", "Just over 1%")], "certa": 2,
                         "explica": P("O VPL base de R$ 3.735 é só 1,2% do valor presente dos fluxos: uma queda de 1,2% no volume já zera.", "The R$ 3,735 base NPV is only 1.2% of the flows' present value: a 1.2% drop in volume already wipes it out.")},
            "bancada": {"tipo": "planilha", "titulo": P("Ponto de virada da Praça Aurora", "Praça Aurora's tipping point"),
                        "instrucao": P("Mude **só os pedidos por ano** até o VPL ficar entre −R$ 2.000 e R$ 0: o ponto de virada.", "Change **only orders per year** until NPV is between −R$ 2,000 and R$ 0: the tipping point."),
                        "celulas": [cel("B2", "Pedidos por ano", "Orders per year", 62500, fmt="int"), cel("B3", "Tíquete médio", "Average ticket", 32),
                                    cel("B4", "Margem de caixa sobre a receita", "Cash margin on revenue", 0.05, fmt="pct"),
                                    cel("B5", "Fluxo anual", "Annual flow", formula="=B2*B3*B4"),
                                    cel("B6", "Fator de anuidade (4 anos, 12%)", "Annuity factor (4 years, 12%)", round(A4, 6), fmt="num", entrada=False),
                                    cel("B7", "Investimento", "Investment", 300000),
                                    cel("B8", "VPL", "NPV", formula="=B5*B6-B7")],
                        "editaveis": ["B2"], "saida": "B8",
                        "meta": {"tipo": "alvo", "celula": "B8", "min": -2000, "max": 0}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("O VPL zera com uns 61.700 pedidos, só 1,2% abaixo do base. O que levar ao comitê?", "NPV hits zero at about 61,700 orders, only 1.2% below the base. What do you take to the committee?"), "opcoes": [
                op("Que a decisão é frágil: o projeto quase não tem folga, e a recomendação depende de reduzir o investimento ou de provar a demanda", "That the decision is fragile: the project has almost no slack, and the recommendation depends on cutting the investment or proving demand", True,
                   "Isso. Um VPL positivo com folga de 1% é quase um empate; o comitê precisa saber.", "Right. A positive NPV with 1% slack is almost a tie; the committee needs to know."),
                op("Que está aprovado, porque o VPL base é positivo", "That it's approved, because base NPV is positive", False, "Esconder o ponto de virada tira do comitê a informação mais importante.", "Hiding the tipping point takes away the committee's most important information."),
                op("Que é só aumentar os pedidos na planilha: com 5% a mais a folga aparece e a recomendação fica bem mais fácil de defender", "That orders can just be raised in the spreadsheet: with 5% more, the slack appears and the recommendation is easier to defend", False, "A planilha não cria clientes.", "The spreadsheet doesn't create customers.")]},
            "pistas": [P("Cada pedido deixa 32 × 5% = R$ 1,60 por ano.", "Each order leaves 32 × 5% = R$ 1.60 a year."),
                       P("O VPL zera quando o fluxo anual × 3,0373 = 300.000.", "NPV hits zero when annual flow × 3.0373 = 300,000."),
                       P("Exemplo resolvido: 300.000 ÷ 3,0373 ÷ 1,60 ≈ 61.733. Com 61.500 pedidos, VPL ≈ −R$ 1.125. Digite 61500.", "Worked example: 300,000 ÷ 3.0373 ÷ 1.60 ≈ 61,733. With 61,500 orders, NPV ≈ −R$ 1,125. Type 61500.")],
            "regra": P("Ache o ponto de virada das premissas principais. Se ele está perto do base, a recomendação precisa de condições.", "Find the tipping point of the main assumptions. If it's close to the base, the recommendation needs conditions."),
        },
        {
            "quem": "vera",
            "pergunta": [P("O Tino montou o adverso assim: **visitantes −15%** e **tíquete +10%**, “para compensar”. O que você diz?", "Tino built the downside like this: **visitors −15%** and **ticket +10%**, “to compensate”. What do you say?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Não é coerente: num cenário ruim, as premissas pioram juntas; o tíquete subindo precisa de uma história que o justifique", "It's not coherent: in a bad scenario, assumptions worsen together; a rising ticket needs a story to justify it", True,
                   "Isso. Cenário é uma história; misturar premissas otimistas no adverso esconde o risco.", "Right. A scenario is a story; mixing upside assumptions into the downside hides the risk."),
                op("Está ótimo: um compensa o outro, e é isso que um bom cenário adverso faz: mostra que o projeto aguenta", "It's great: one offsets the other, and that's what a good adverse scenario does: it shows the project holds", False, "Compensar dentro do adverso deixa ele parecido com o base, e o comitê não vê o risco.", "Offsetting within the downside makes it look like the base, and the committee doesn't see the risk."),
                op("Tanto faz: cenário é chute", "It doesn't matter: scenarios are guesses", False, "Cenários bons são justificados com fontes e histórias.", "Good scenarios are justified with sources and stories.")]},
            "pistas": [P("O que acontece com o tíquete numa recessão?", "What happens to the ticket in a recession?"),
                       P("As premissas de um cenário precisam contar a mesma história.", "A scenario's assumptions have to tell the same story."),
                       P("Exemplo resolvido: adverso = visitantes −15%, tíquete −5%, prazo do cartão igual ou maior. Tudo vem da mesma causa.", "Worked example: downside = visitors −15%, ticket −5%, card terms equal or longer. Everything comes from the same cause.")],
            "regra": P("Um cenário é uma história com premissas que andam juntas. Não compense dentro do cenário ruim.", "A scenario is a story with assumptions that move together. Don't offset within the bad scenario."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("O comitê dá chances à Praça Aurora: **base 50%** (VPL R$ 3.735), **otimista 25%** com fluxo de R$ 110 mil (VPL R$ 34.108) e **adverso 25%** (VPL −R$ 41.825). Qual o **VPL esperado**?",
                       "The committee assigns chances to Praça Aurora: **base 50%** (NPV R$ 3,735), **upside 25%** with a R$ 110k flow (NPV R$ 34,108) and **downside 25%** (NPV −R$ 41,825). What is the **expected NPV**?")],
        "resposta": num(POND, 5, [(V_BASE, 5, "Esse é só o base. Pese os três pelas chances.", "That's just the base. Weight all three by their chances."),
                                  ((V_BASE + V_OT + V_ADV) / 3, 5, "Média simples ignora as chances: o base pesa 50%.", "A simple average ignores the chances: the base weighs 50%.")], casas=0, unidade=("R$", "R$")),
        "pistas": [P("Multiplique cada VPL pela sua chance e some.", "Multiply each NPV by its chance and add."),
                   P("0,5 × 3.735 + 0,25 × 34.108 + 0,25 × (−41.825).", "0.5 × 3,735 + 0.25 × 34,108 + 0.25 × (−41,825)."),
                   P("Exemplo resolvido: 1.867 + 8.527 − 10.456 ≈ −R$ 62. Na média, o projeto empata ou perde um pouco.", "Worked example: 1,867 + 8,527 − 10,456 ≈ −R$ 62. On average, the project breaks even or loses a little.")],
        "regra": P("Quando o adverso perde mais do que o otimista ganha, o valor esperado fica abaixo do base. Mostre a assimetria.", "When the downside loses more than the upside gains, the expected value falls below the base. Show the asymmetry."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("O que é um cenário adverso bem feito?", "What is a well-built downside scenario?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Premissas que pioram juntas, com uma história e uma fonte", "Assumptions that worsen together, with a story and a source", True, "Isso.", "Right."),
                     op("O base com tudo 50% pior, sem precisar explicar o motivo", "The base with everything 50% worse, with no need to explain why", False, "Isso é um choque extremo sem história.", "That's an extreme shock with no story.")]}}],
    "diario": P("Cenários são histórias coerentes (base, otimista, adverso). O ponto de virada diz quanto uma premissa aguenta antes de o VPL zerar; perto do base = decisão frágil. Valor esperado = Σ chance × VPL; mostre também a perda possível.",
                "Scenarios are coherent stories (base, upside, downside). The tipping point says how much an assumption can take before NPV hits zero; close to the base = a fragile decision. Expected value = Σ chance × NPV; also show the possible loss."),
}

# ---------------------------------------------------------------------------------------------------
TAXA_108 = 100000 * sum(1 / 1.108 ** t for t in range(1, 5)) - 300000
TAXA_132 = 100000 * sum(1 / 1.132 ** t for t in range(1, 5)) - 300000

sensibilidade = {
    "id": "uma-premissa-por-vez", "mundo": "16", "quem": "vera",
    "titulo": P("Uma premissa por vez", "One assumption at a time"),
    "seo": {"slug": "analise-de-sensibilidade-tornado",
            "titulo": P("Análise de sensibilidade: o tornado", "Sensitivity analysis: the tornado chart"),
            "descricao": P("Aprenda a fazer análise de sensibilidade: mexer uma premissa por vez, ordenar o impacto num gráfico tornado e saber quais premissas pedem mais fonte.",
                           "Learn sensitivity analysis: move one assumption at a time, rank the impact in a tornado chart and know which assumptions need the best sources.")},
    "abertura": P("A Vera desenrola na Sala de Cenários um papel comprido com barras deitadas, a maior em cima, a menor embaixo: parece um funil de vento. “Isto é um tornado. Ele não diz se o projeto é bom. Diz em que premissa você precisa gastar seu tempo”.",
                  "Vera unrolls in the Scenarios Room a long sheet with horizontal bars, the biggest on top, the smallest at the bottom: it looks like a funnel of wind. “This is a tornado. It doesn't say whether the project is good. It says which assumption deserves your time”."),
    "licao": {
        "ideia": [P("Na **análise de sensibilidade**, você mexe **uma premissa por vez**, mantendo as outras no base, e anota quanto o resultado muda. Assim cada efeito fica isolado.",
                    "In **sensitivity analysis**, you move **one assumption at a time**, keeping the others at base, and note how much the result changes. That way each effect is isolated."),
                  P("Ordenando os impactos do maior para o menor, nasce o **gráfico tornado**. As premissas do topo são as que pedem mais pesquisa, mais fonte e mais conversa com o comitê.",
                    "Ranking the impacts from largest to smallest gives the **tornado chart**. The assumptions at the top are the ones that need the most research, sources and discussion with the committee.")],
        "termos": [
            termo("Sensibilidade", "Sensitivity", "Quanto o resultado muda quando uma premissa muda, com as outras paradas.", "How much the result changes when one assumption changes, with the others held still.",
                  "Quanto a conta de luz sobe se o chuveiro ficar 5 minutos a mais por dia.", "How much the power bill rises if the shower runs 5 more minutes a day."),
            termo("Gráfico tornado", "Tornado chart", "Barras do impacto de cada premissa, da maior para a menor.", "Bars showing each assumption's impact, from largest to smallest."),
            termo("Tabela de duas entradas", "Two-way table", "Grade com o resultado para combinações de duas premissas.", "A grid with the result for combinations of two assumptions.",
                  "A tabela de frete por peso e distância.", "The shipping table by weight and distance."),
        ],
        "exemplo": {
            "contexto": P("Um projeto tem VPL de **R$ 50 mil**. Com o preço 10% menor, vai a **R$ 10 mil**; com o custo 10% maior, a **R$ 30 mil**; com a taxa 1 ponto maior, a **R$ 42 mil**.", "A project has NPV of **R$ 50k**. With price 10% lower, it goes to **R$ 10k**; with cost 10% higher, to **R$ 30k**; with the rate 1 point higher, to **R$ 42k**."),
            "passos": [P("Impactos: preço −40 mil; custo −20 mil; taxa −8 mil.", "Impacts: price −40k; cost −20k; rate −8k."),
                       P("Tornado: **preço** no topo, depois custo, depois taxa.", "Tornado: **price** on top, then cost, then rate."),
                       P("A pesquisa de preço merece mais tempo que um décimo de ponto na taxa.", "Price research deserves more time than a tenth of a point on the rate.")],
            "conclusao": P("Sensibilidade não é cenário: ela isola efeitos; o cenário junta premissas numa história.", "Sensitivity isn't a scenario: it isolates effects; a scenario combines assumptions into a story."),
        },
        "confira": {
            "pergunta": P("Na análise de sensibilidade, as outras premissas ficam…", "In sensitivity analysis, the other assumptions stay…"),
            "opcoes": [op("No valor base", "At their base value", True, "Isso: uma por vez.", "Right: one at a time."),
                       op("No pior valor", "At their worst value", False, "Aí vira cenário de estresse.", "Then it becomes a stress scenario."),
                       op("Mudando juntas", "Changing together", False, "Assim não dá para saber qual causou o efeito.", "Then you can't tell which caused the effect.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("Na Praça Aurora (VPL base R$ 3.735), se o **fluxo anual cai 10%**, para R$ 90 mil, qual o **VPL**? (Fator de anuidade 3,0373.)", "At Praça Aurora (base NPV R$ 3,735), if the **annual flow falls 10%**, to R$ 90k, what is **NPV**? (Annuity factor 3.0373.)")],
            "resposta": num(V_T10, 5, [(V_BASE * 0.9, 5, "O VPL não cai 10%: o investimento fica inteiro.", "NPV doesn't fall 10%: the investment stays whole."),
                                       (90000 * 4 - 300000, 5, "Faltou descontar: use o fator de anuidade.", "Discounting is missing: use the annuity factor.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("VPL = fluxo × 3,0373 − 300.000.", "NPV = flow × 3.0373 − 300,000."),
                       P("90.000 × 3,0373.", "90,000 × 3.0373."),
                       P("Exemplo resolvido: 273.361 − 300.000 ≈ −R$ 26.639.", "Worked example: 273,361 − 300,000 ≈ −R$ 26,639.")],
            "regra": P("Sensibilidade: mude uma premissa, segure as outras, anote o efeito.", "Sensitivity: change one assumption, hold the others, note the effect."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Fiz a sensibilidade das quatro premissas da Praça, ±10% em três delas (na taxa, ±1,2 ponto). No prazo, que o contrato conta em anos inteiros, usei ±1 ano. Qual delas manda mais?", "I ran sensitivity on the food court's four assumptions, ±10% on three of them (on the rate, ±1.2 points). For the term, which the contract counts in whole years, I used ±1 year. Which one matters most?")],
            "dados": {"legenda": P("Sensibilidade do VPL da Praça Aurora · VPL base R$ 3.735, em R$", "Praça Aurora NPV sensitivity · base NPV R$ 3,735, in R$"),
                      "colunas": [P("premissa", "assumption"), P("VPL no valor menor", "NPV at the lower value"), P("VPL no valor maior", "NPV at the higher value"), P("largura da barra", "bar width")],
                      "linhas": [[P("fluxo anual (±10%)", "annual flow (±10%)"), round(V_T10), round(V_OT), round(V_OT - V_T10)],
                                 [P("investimento (±10%)", "investment (±10%)"), round(V_BASE + 30000), round(V_BASE - 30000), 60000],
                                 [P("taxa de desconto (10,8% e 13,2%)", "discount rate (10.8% and 13.2%)"), round(TAXA_108), round(TAXA_132), round(TAXA_108 - TAXA_132)],
                                 [P("prazo (3 e 5 anos)", "term (3 and 5 years)"), round(100000 * sum(1 / 1.12 ** t for t in range(1, 4)) - 300000), round(100000 * sum(1 / 1.12 ** t for t in range(1, 6)) - 300000),
                                  round(100000 * (1 / 1.12 ** 4 + 1 / 1.12 ** 5))]]},
            "previsao": {"pergunta": P("Antes de ler a tabela: qual barra deve ficar no topo do tornado?", "Before reading the table: which bar should top the tornado?"),
                         "opcoes": [P("Taxa de desconto", "Discount rate"), P("Fluxo anual", "Annual flow"), P("Prazo", "Term")], "certa": 2,
                         "explica": P("O prazo de 3 ou 5 anos tira ou põe um ano inteiro de fluxo: a barra dele (≈ R$ 120 mil) é a maior. Logo depois vem o fluxo anual (≈ R$ 61 mil). Mas repare no tamanho do choque: 1 ano em 4 é 25%, não 10%. Com ±10% no prazo (3,6 a 4,4 anos), a barra teria uns R$ 48 mil e ficaria atrás do fluxo e do investimento.", "A 3- or 5-year term removes or adds a whole year of flow: its bar (≈ R$ 120k) is the largest. Right after comes the annual flow (≈ R$ 61k). But look at the size of the shock: 1 year in 4 is 25%, not 10%. With ±10% on the term (3.6 to 4.4 years), its bar would be about R$ 48k, behind the flow and the investment.")},
            "resposta": {"tipo": "escolha", "pergunta": P("Com o tornado em mãos, onde o analista deve gastar mais pesquisa?", "With the tornado in hand, where should the analyst spend the most research?"), "opcoes": [
                op("No prazo do contrato e no fluxo anual: são as barras maiores", "On the contract term and the annual flow: they're the biggest bars", True,
                   "Isso. Confirmar a concessão e a demanda vale mais que discutir décimos da taxa.", "Right. Confirming the concession and demand is worth more than arguing tenths of the rate."),
                op("Na taxa de desconto: é a mais técnica e a que o comitê mais costuma questionar", "On the discount rate: it's the most technical one and the one committees question most", False, "Ela importa, mas a barra dela é a menor das quatro.", "It matters, but its bar is the smallest of the four."),
                op("Em todas igualmente", "On all of them equally", False, "O tornado existe justamente para priorizar.", "The tornado exists precisely to prioritise.")]},
            "pistas": [P("Compare a coluna “largura da barra”.", "Compare the “bar width” column."),
                       P("Ordene da maior para a menor.", "Rank from largest to smallest."),
                       P("Exemplo resolvido: prazo ≈ 120 mil, fluxo ≈ 61 mil, investimento 60 mil, taxa ≈ 15 mil. Com estas faixas, prazo e fluxo no topo.", "Worked example: term ≈ 120k, flow ≈ 61k, investment 60k, rate ≈ 15k. With these ranges, term and flow on top.")],
            "regra": P("O tornado ordena as premissas pelo impacto. As do topo pedem as melhores fontes e entram na conversa com o comitê. Escreva a faixa de cada barra: choques de tamanhos diferentes não se comparam direto.", "The tornado ranks assumptions by impact. Those on top need the best sources and go into the committee discussion. Write down each bar's range: shocks of different sizes don't compare directly."),
        },
        {
            "quem": "fox",
            "pergunta": [P("Em **porcentagem**, quanto o fluxo anual da Praça pode cair antes de o VPL zerar?", "As a **percentage**, how far can the food court's annual flow fall before NPV hits zero?")],
            "resposta": num(QUEDA_ZERA, 0.03, [(10, 0.05, "Com −10% o VPL já está bem negativo. A folga é bem menor.", "At −10% NPV is already well negative. The slack is much smaller.")], casas=2, unidade=("%", "%")),
            "pistas": [P("O VPL zera quando o valor presente dos fluxos cai de 303.735 para 300.000.", "NPV hits zero when the flows' present value falls from 303,735 to 300,000."),
                       P("Queda = VPL base ÷ valor presente dos fluxos.", "Drop = base NPV ÷ present value of flows."),
                       P("Exemplo resolvido: 3.735 ÷ 303.735 ≈ 1,23%.", "Worked example: 3,735 ÷ 303,735 ≈ 1.23%.")],
            "regra": P("Folga de uma premissa = quanto ela pode piorar até o VPL zerar. Em % do valor presente, fica fácil de comparar.", "An assumption's slack = how far it can worsen until NPV hits zero. As a % of present value, it's easy to compare."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("O Tino mudou **todas as premissas 10% para pior ao mesmo tempo** e chamou de “análise de sensibilidade”. O comitê pergunta: está certo?", "Tino moved **all assumptions 10% worse at the same time** and called it “sensitivity analysis”. The committee asks: is that right?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("Não: isso é um choque combinado; sensibilidade isola uma premissa por vez para saber qual pesa mais", "No: that's a combined shock; sensitivity isolates one assumption at a time to know which weighs most", True,
               "Isso. O choque combinado pode ser útil como estresse, mas não diz onde está o risco.", "Right. A combined shock can be useful as a stress test, but it doesn't say where the risk is."),
            op("Sim: é mais conservador, e assim uma só conta já mostra o pior caso e também a premissa que pesa mais", "Yes: it's more conservative, and a single calculation shows both the worst case and which assumption weighs most", False, "Conservador, talvez; mas não mostra qual premissa causa o efeito.", "Conservative, maybe; but it doesn't show which assumption causes the effect."),
            op("Sim, se for 20%", "Yes, if it's 20%", False, "O tamanho do choque não é o problema; o problema é mexer em tudo junto.", "The shock's size isn't the problem; moving everything at once is.")]},
        "pistas": [P("Se tudo muda junto, dá para saber qual premissa causou o quê?", "If everything changes together, can you tell which assumption caused what?"),
                   P("Sensibilidade: uma por vez. Cenário ou estresse: várias juntas.", "Sensitivity: one at a time. Scenario or stress: several together."),
                   P("Exemplo resolvido: refaça com uma premissa por vez, monte o tornado e mantenha o choque combinado como teste de estresse.", "Worked example: redo with one assumption at a time, build the tornado and keep the combined shock as a stress test.")],
        "regra": P("Sensibilidade isola; cenário conta uma história; estresse testa o pior plausível. Cada um responde uma pergunta.", "Sensitivity isolates; a scenario tells a story; stress tests the plausible worst. Each answers a question."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("No gráfico tornado, a premissa do topo é…", "On a tornado chart, the assumption on top is…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("A que mais mexe no resultado", "The one that moves the result the most", True, "Isso: merece mais pesquisa.", "Right: it deserves the most research."),
                     op("A mais arriscada de acontecer", "The one most likely to happen", False, "O tornado mede impacto, não probabilidade.", "The tornado measures impact, not probability.")]}}],
    "diario": P("Sensibilidade: uma premissa por vez, as outras no base. O tornado ordena os impactos e mostra onde pesquisar. Folga = quanto a premissa aguenta até o VPL zerar. Mexer em tudo junto é estresse, não sensibilidade.",
                "Sensitivity: one assumption at a time, the rest at base. The tornado ranks impacts and shows where to research. Slack = how much the assumption can take before NPV hits zero. Moving everything together is stress, not sensitivity."),
}

# ===================================================================================================
# MUNDO 17 · RISK
# ===================================================================================================
EV_DISC = 0.3 * -50000 + 0.7 * 40000
assert EV_DISC == 13000

monte_carlo = {
    "id": "mil-futuros-possiveis", "mundo": "17", "quem": "fox",
    "titulo": P("Mil futuros possíveis", "A thousand possible futures"),
    "seo": {"slug": "simulacao-de-monte-carlo-em-financas",
            "titulo": P("Simulação de Monte Carlo em finanças", "Monte Carlo simulation in finance"),
            "descricao": P("Entenda a simulação de Monte Carlo num projeto: sortear mil cenários de demanda, ver a distribuição do VPL e a chance de prejuízo, de forma interativa.",
                           "Understand Monte Carlo simulation on a project: draw a thousand demand scenarios, see the NPV distribution and the chance of loss, interactively.")},
    "abertura": P("O Laboratório de Risco tem uma máquina antiga cheia de bolinhas numeradas, como num sorteio. A Fox gira a manivela: “Três cenários são três fotos. Mil sorteios são um filme do que pode acontecer. É isso que o comitê quer ver quando pergunta qual a chance de dar errado”.",
                  "The Risk Lab has an old machine full of numbered balls, like a lottery. Fox turns the crank: “Three scenarios are three photos. A thousand draws are a film of what might happen. That's what the committee wants to see when it asks what the chance of failure is”."),
    "licao": {
        "ideia": [P("Uma premissa incerta não é um número: é uma **distribuição**, com valores mais e menos prováveis. O **valor esperado** é a média pesada pelas probabilidades.",
                    "An uncertain assumption isn't a number: it's a **distribution**, with more and less likely values. The **expected value** is the probability-weighted average."),
                  P("Na **simulação de Monte Carlo**, o modelo sorteia a premissa muitas vezes, calcula o VPL de cada sorteio e mostra a **distribuição dos resultados**: a média, a chance de VPL negativo e os piores casos.",
                    "In **Monte Carlo simulation**, the model draws the assumption many times, calculates each draw's NPV and shows the **distribution of outcomes**: the mean, the chance of negative NPV and the worst cases.")],
        "termos": [
            termo("Distribuição", "Distribution", "Os valores possíveis de uma premissa e a chance de cada um.", "An assumption's possible values and each one's chance.",
                  "O tempo de viagem até o trabalho: em geral 30 minutos, às vezes 50.", "Travel time to work: usually 30 minutes, sometimes 50."),
            termo("Monte Carlo", "Monte Carlo", "Sortear muitos cenários e calcular o resultado de cada um para ver a distribuição.", "Drawing many scenarios and calculating each one's result to see the distribution."),
            termo("Percentil 5", "5th percentile", "O valor abaixo do qual estão os 5% piores resultados.", "The value below which the worst 5% of outcomes lie.",
                  "O dia mais lento em 20 idas ao trabalho.", "The slowest day in 20 trips to work."),
        ],
        "exemplo": {
            "contexto": P("Um quiosque tem **30% de chance** de VPL de **−R$ 50 mil** e **70%** de VPL de **+R$ 40 mil**.", "A kiosk has a **30% chance** of NPV **−R$ 50k** and **70%** of NPV **+R$ 40k**."),
            "passos": [P("Valor esperado = 0,3 × (−50) + 0,7 × 40 = −15 + 28 = **R$ 13 mil**.", "Expected value = 0.3 × (−50) + 0.7 × 40 = −15 + 28 = **R$ 13k**."),
                       P("Chance de VPL negativo = **30%**.", "Chance of negative NPV = **30%**."),
                       P("Média positiva e uma chance em três de perder: são duas informações diferentes.", "A positive mean and a one-in-three chance of losing: two different pieces of information.")],
            "conclusao": P("O Monte Carlo faz a mesma conta com mil cenários em vez de dois.", "Monte Carlo does the same calculation with a thousand scenarios instead of two."),
        },
        "confira": {
            "pergunta": P("Se a média dos mil VPLs sorteados é positiva, o projeto…", "If the mean of a thousand drawn NPVs is positive, the project…"),
            "opcoes": [op("Ainda pode ter grande chance de VPL negativo", "Can still have a high chance of negative NPV", True, "Isso: média e chance de perda são coisas diferentes.", "Right: the mean and the chance of loss are different things."),
                       op("Com certeza dá lucro", "Will certainly make a profit", False, "Média positiva não garante nada em cada caso.", "A positive mean guarantees nothing in each case."),
                       op("Tem risco zero", "Has zero risk", False, "O risco está na dispersão, não na média.", "Risk lives in the spread, not the mean.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Um projeto tem **30%** de chance de VPL de **−R$ 50 mil** e **70%** de VPL de **+R$ 40 mil**. Qual o **VPL esperado**?", "A project has a **30%** chance of NPV **−R$ 50k** and **70%** of NPV **+R$ 40k**. What is the **expected NPV**?")],
            "resposta": num(EV_DISC, 0.5, [(-5000, 0.5, "Média simples ignora as chances.", "A simple average ignores the chances."),
                                           (28000, 0.5, "Faltou a parte negativa: −50 mil × 30%.", "The negative part is missing: −50k × 30%.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Multiplique cada resultado pela chance.", "Multiply each outcome by its chance."),
                       P("0,3 × (−50.000) + 0,7 × 40.000.", "0.3 × (−50,000) + 0.7 × 40,000."),
                       P("Exemplo resolvido: −15.000 + 28.000 = R$ 13.000.", "Worked example: −15,000 + 28,000 = R$ 13,000.")],
            "regra": P("Valor esperado = Σ probabilidade × resultado. Mostre também a chance de perda.", "Expected value = Σ probability × outcome. Also show the chance of loss."),
        },
        {
            "quem": "tino",
            "pergunta": [P("A Praça Aurora tem VPL de R$ 3.735 no base. A demanda é incerta, mas o VPL é positivo: a chance de dar prejuízo deve ser pequena, né?", "Praça Aurora has a R$ 3,735 base NPV. Demand is uncertain, but NPV is positive: the chance of a loss must be small, right?")],
            "previsao": {"pergunta": P("Com a demanda variando uns 10% para cima ou para baixo, a chance de VPL negativo fica perto de…", "With demand varying about 10% up or down, the chance of negative NPV is close to…"),
                         "opcoes": [P("5%", "5%"), P("20%", "20%"), P("45%", "45%")], "certa": 2,
                         "explica": P("O VPL base é só 1,2% do valor dos fluxos. Qualquer variação de demanda para baixo maior que 1,2% já deixa o VPL negativo: é quase cara ou coroa.", "Base NPV is only 1.2% of the flows' value. Any downward demand swing above 1.2% already makes NPV negative: it's almost a coin toss.")},
            "bancada": {"tipo": "simulacao", "investimento": 300000, "fluxo": 100000, "anos": 4, "taxa": 12, "desvio": 0, "desvioMax": 40, "n": 1000, "semente": 7, "escala": 200000,
                        "titulo": P("Mil futuros da Praça Aurora", "A thousand futures for Praça Aurora"),
                        "instrucao": P("Aumente a **incerteza da demanda** e veja a chance de VPL negativo crescer até pelo menos 40%.", "Raise the **demand uncertainty** and watch the chance of negative NPV grow to at least 40%."),
                        "meta": {"tipo": "probNeg", "min": 0.4}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Com só 5% de desvio, a chance de VPL negativo já passa de 40%, e o VPL médio continua positivo. O que você diz ao comitê?", "With only 5% deviation, the chance of negative NPV already exceeds 40%, and mean NPV stays positive. What do you tell the committee?"), "opcoes": [
                op("Que o projeto é quase um empate: com a margem atual, a chance de perder é perto de metade, e só melhora se o investimento cair ou a demanda for comprovada", "That the project is almost a tie: with the current margin, the chance of losing is close to half, and it only improves if the investment falls or demand is proven", True,
                   "Isso. Monte Carlo transforma “VPL positivo” em “chance de perda de 45%”, uma frase que o comitê entende.", "Right. Monte Carlo turns “positive NPV” into “a 45% chance of loss”, a sentence the committee understands."),
                op("Que está aprovado, porque a média é positiva", "That it's approved, because the mean is positive", False, "A média esconde que quase metade dos futuros perde dinheiro.", "The mean hides that almost half the futures lose money."),
                op("Que é preciso rodar mais simulações até a chance cair", "That more simulations are needed until the chance falls", False, "Mais sorteios só deixam a estimativa mais precisa; não mudam o risco.", "More draws only make the estimate more precise; they don't change the risk.")]},
            "pistas": [P("Comece em 0% e suba aos poucos.", "Start at 0% and raise it gradually."),
                       P("Repare que a chance de prejuízo sobe muito rápido: o VPL base está colado no zero.", "Notice the chance of loss rises very fast: base NPV is glued to zero."),
                       P("Exemplo resolvido: com 5% de desvio, a chance de VPL negativo fica perto de 41%; com 10%, uns 46%.", "Worked example: with 5% deviation, the chance of negative NPV is about 41%; with 10%, about 46%.")],
            "regra": P("Monte Carlo mostra a distribuição do resultado. VPL médio positivo com folga pequena pode esconder quase 50% de chance de perda.", "Monte Carlo shows the distribution of outcomes. A positive mean NPV with small slack can hide almost a 50% chance of loss."),
        },
        {
            "quem": "vera",
            "pergunta": [P("O que de fato reduz a chance de VPL negativo da Praça Aurora?", "What actually reduces Praça Aurora's chance of negative NPV?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Aumentar a folga: negociar um investimento menor, um contrato mais longo ou comprovar a demanda antes de investir", "Increase the slack: negotiate a smaller investment, a longer contract or prove demand before investing", True,
                   "Isso. Risco se reduz mudando o projeto ou o que se sabe sobre ele, não a planilha.", "Right. Risk is reduced by changing the project or what's known about it, not the spreadsheet."),
                op("Diminuir o desvio na bancada", "Lower the deviation on the workbench", False, "Diminuir o desvio sem novas informações é fingir que a incerteza sumiu.", "Lowering the deviation without new information is pretending the uncertainty vanished."),
                op("Usar uma taxa de desconto menor, que aumenta o VPL de todos os futuros de uma vez e afasta o zero", "Use a lower discount rate, which raises the NPV of every future at once and moves them away from zero", False, "A taxa vem do custo de capital, não do desejo de aprovar.", "The rate comes from the cost of capital, not the wish to approve.")]},
            "pistas": [P("O que faz o VPL base ficar mais longe do zero?", "What moves base NPV further from zero?"),
                       P("E o que diminui a incerteza de verdade, e não só na planilha?", "And what reduces uncertainty for real, not just in the spreadsheet?"),
                       P("Exemplo resolvido: um investimento de R$ 270 mil daria VPL base de uns R$ 34 mil, e a chance de perda cairia muito.", "Worked example: a R$ 270k investment would give a base NPV of about R$ 34k, and the chance of loss would fall a lot.")],
            "regra": P("Risco se reduz com folga e informação: investimento menor, contrato melhor, demanda comprovada. Não com premissas mais otimistas.", "Risk is reduced with slack and information: smaller investment, better contract, proven demand. Not with more optimistic assumptions."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: uma cozinha central tem estes cenários de VPL: **muito adverso 10%** (−R$ 80 mil), **adverso 25%** (−R$ 20 mil), **base 45%** (+R$ 30 mil), **otimista 20%** (+R$ 70 mil). Qual a **chance de VPL negativo**, em %?",
                       "Committee case: a central kitchen has these NPV scenarios: **severe downside 10%** (−R$ 80k), **downside 25%** (−R$ 20k), **base 45%** (+R$ 30k), **upside 20%** (+R$ 70k). What is the **chance of negative NPV**, in %?")],
        "resposta": num(35, 0.05, [(25, 0.05, "Faltou o muito adverso, que também é negativo.", "The severe downside is missing; it's negative too."),
                                   (10, 0.05, "O adverso também tem VPL negativo.", "The downside also has negative NPV.")], casas=0, unidade=("%", "%")),
        "pistas": [P("Quais cenários têm VPL abaixo de zero?", "Which scenarios have NPV below zero?"),
                   P("Some as chances deles.", "Add their chances."),
                   P("Exemplo resolvido: 10% + 25% = 35%.", "Worked example: 10% + 25% = 35%.")],
        "regra": P("Chance de perda = soma das probabilidades dos resultados negativos. Vai junto com o valor esperado no memorando.", "Chance of loss = sum of the probabilities of negative outcomes. It goes alongside the expected value in the memo."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Rodar mais simulações de Monte Carlo reduz o risco do projeto?", "Does running more Monte Carlo simulations reduce the project's risk?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Não: só deixa a estimativa da distribuição mais precisa", "No: it only makes the distribution estimate more precise", True, "Isso.", "Right."),
                     op("Sim: com mais sorteios, os resultados ruins vão sendo compensados", "Yes: with more draws, the bad results are gradually offset by good ones", False, "O risco é do projeto, não da simulação.", "The risk belongs to the project, not the simulation.")]}}],
    "diario": P("Premissa incerta é uma distribuição. Valor esperado = Σ probabilidade × resultado; chance de perda = soma das probabilidades negativas. Monte Carlo sorteia muitos cenários e mostra a média, a chance de VPL negativo e os piores casos. Risco cai com folga e informação, não com otimismo.",
                "An uncertain assumption is a distribution. Expected value = Σ probability × outcome; chance of loss = sum of negative probabilities. Monte Carlo draws many scenarios and shows the mean, the chance of negative NPV and the worst cases. Risk falls with slack and information, not optimism."),
}

# ---------------------------------------------------------------------------------------------------
def caixa6(queda):
    return 120000 + 6 * (200000 * (1 - queda) * 0.4 - 70000)


assert caixa6(0) == 180000 and 0 <= caixa6(0.37) <= 6000 and caixa6(0.36) > 6000 and caixa6(0.38) < 0

estresse = {
    "id": "o-teste-de-estresse", "mundo": "17", "quem": "vera",
    "titulo": P("O teste de estresse", "The stress test"),
    "seo": {"slug": "teste-de-estresse-de-caixa",
            "titulo": P("Teste de estresse de caixa: aula grátis", "Cash stress test: free lesson"),
            "descricao": P("Aprenda a fazer um teste de estresse de caixa: quanto a receita pode cair antes de o caixa acabar, quantos meses a empresa aguenta e o caixa mínimo.",
                           "Learn to run a cash stress test: how far revenue can fall before cash runs out, how many months the company lasts and the minimum cash.")},
    "abertura": P("No fundo do Laboratório de Risco há uma câmara de testes, como as de túnel de vento. A Vera aperta um botão e as luzes piscam: “Aqui a gente não pergunta o que é provável. Pergunta o que quebra a empresa, e quanto falta para chegar lá”.",
                  "At the back of the Risk Lab there's a test chamber, like a wind tunnel's. Vera presses a button and the lights flicker: “Here we don't ask what's likely. We ask what breaks the company, and how far we are from it”."),
    "licao": {
        "ideia": [P("O **teste de estresse** aplica um choque severo, mas plausível (receita bem menor, prazo de recebimento maior, juros mais altos), e olha o **caixa** mês a mês. A pergunta é: a empresa atravessa o choque sem o caixa acabar?",
                    "A **stress test** applies a severe but plausible shock (much lower revenue, longer receivable terms, higher interest) and watches **cash** month by month. The question is: does the company get through the shock without running out of cash?"),
                  P("Duas medidas ajudam: o **fôlego** (meses até o caixa acabar com a queima atual) e o **ponto de quebra** (o tamanho do choque que zera o caixa num prazo). O **caixa mínimo** é a reserva para atravessar o choque.",
                    "Two measures help: the **runway** (months until cash runs out at the current burn) and the **breaking point** (the shock size that zeroes cash within a period). **Minimum cash** is the reserve to get through the shock.")],
        "termos": [
            termo("Queima de caixa", "Cash burn", "Quanto caixa a empresa consome por mês quando o resultado é negativo.", "How much cash the company consumes per month when the result is negative.",
                  "Quanto a poupança diminui por mês num período sem salário.", "How much savings shrink per month in a period without salary."),
            termo("Fôlego (runway)", "Runway", "Caixa ÷ queima mensal: quantos meses até acabar.", "Cash ÷ monthly burn: how many months until it runs out.",
                  "Com 6 mil guardados e gastando 1 mil por mês, você aguenta 6 meses.", "With 6k saved and spending 1k a month, you last 6 months."),
            termo("Teste de estresse", "Stress test", "Choque severo e plausível aplicado ao modelo para ver se a empresa resiste.", "A severe, plausible shock applied to the model to see whether the company holds up."),
        ],
        "exemplo": {
            "contexto": P("Uma loja tem **R$ 90 mil** em caixa. Num choque, passa a perder **R$ 15 mil por mês**.", "A shop has **R$ 90k** in cash. In a shock, it starts losing **R$ 15k a month**."),
            "passos": [P("Fôlego = 90.000 ÷ 15.000 = **6 meses**.", "Runway = 90,000 ÷ 15,000 = **6 months**."),
                       P("Se o choque deve durar 8 meses, faltam **R$ 30 mil**.", "If the shock should last 8 months, **R$ 30k** is missing."),
                       P("A empresa precisa de reserva, linha de crédito ou corte de custos fixos antes do choque.", "The company needs a reserve, a credit line or fixed-cost cuts before the shock.")],
            "conclusao": P("Empresas quebram por falta de caixa, não por falta de lucro no longo prazo.", "Companies break for lack of cash, not for lack of long-run profit."),
        },
        "confira": {
            "pergunta": P("Caixa de R$ 120 mil, queima de R$ 20 mil por mês. O fôlego é…", "Cash R$ 120k, burn R$ 20k a month. The runway is…"),
            "opcoes": [op("6 meses", "6 months", True, "Isso: 120 ÷ 20.", "Right: 120 ÷ 20."),
                       op("20 meses", "20 months", False, "Divida o caixa pela queima.", "Divide cash by the burn."),
                       op("1/6 de mês", "1/6 of a month", False, "Inverteu a divisão.", "The division is flipped.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("A Rota Fresca tem **R$ 180 mil** em caixa. Num estresse, ela queimaria **R$ 30 mil por mês**. Qual o **fôlego**, em meses?", "Rota Fresca has **R$ 180k** in cash. In a stress case, it would burn **R$ 30k a month**. What is the **runway**, in months?")],
            "resposta": num(6, 0.01, [(5400000, 1, "Você multiplicou. Divida o caixa pela queima.", "You multiplied. Divide cash by the burn.")], casas=0, unidade=("meses", "months")),
            "pistas": [P("Quantos meses de 30 mil cabem em 180 mil?", "How many months of 30k fit in 180k?"),
                       P("Caixa ÷ queima.", "Cash ÷ burn."),
                       P("Exemplo resolvido: 180.000 ÷ 30.000 = 6 meses.", "Worked example: 180,000 ÷ 30,000 = 6 months.")],
            "regra": P("Fôlego = caixa ÷ queima mensal. O comitê compara com quanto o choque deve durar.", "Runway = cash ÷ monthly burn. The committee compares it with how long the shock should last."),
        },
        {
            "quem": "tino",
            "pergunta": [P("O banco quer saber quanto a receita da Praça pode cair antes de o caixa acabar em **6 meses**. Eu chutei 10%.", "The bank wants to know how far the food court's revenue can fall before cash runs out in **6 months**. I guessed 10%.")],
            "previsao": {"pergunta": P("Com margem de contribuição de 40% e fixos de R$ 70 mil, o caixa de R$ 120 mil aguenta uma queda de receita de…", "With a 40% contribution margin and R$ 70k fixed costs, R$ 120k of cash can bear a revenue drop of…"),
                         "opcoes": [P("Uns 10%", "About 10%"), P("Uns 37%", "About 37%"), P("Uns 70%", "About 70%")], "certa": 1,
                         "explica": P("Sem queda, sobra R$ 10 mil por mês. Para o caixa durar exatos 6 meses, o resultado pode chegar a −R$ 20 mil por mês: a receita pode cair uns 37%.", "With no drop, R$ 10k a month is left over. For cash to last exactly 6 months, the result can reach −R$ 20k a month: revenue can fall about 37%.")},
            "bancada": {"tipo": "planilha", "titulo": P("Estresse de caixa da Praça Aurora (6 meses)", "Praça Aurora cash stress (6 months)"),
                        "instrucao": P("Mude **só a queda da receita** até o caixa depois de 6 meses ficar entre R$ 0 e R$ 6 mil: o ponto de quebra.", "Change **only the revenue drop** until cash after 6 months is between R$ 0 and R$ 6k: the breaking point."),
                        "celulas": [cel("B2", "Caixa inicial", "Opening cash", 120000), cel("B3", "Receita mensal normal", "Normal monthly revenue", 200000),
                                    cel("B4", "Margem de contribuição", "Contribution margin", 0.4, fmt="pct"), cel("B5", "Custos fixos mensais", "Monthly fixed costs", 70000),
                                    cel("B6", "Queda da receita no estresse", "Revenue drop under stress", 0, fmt="pct"),
                                    cel("B7", "Meses de estresse", "Stress months", 6, fmt="int", entrada=False),
                                    cel("B8", "Resultado mensal no estresse", "Monthly result under stress", formula="=B3*(1-B6)*B4-B5"),
                                    cel("B9", "Caixa depois do estresse", "Cash after the stress", formula="=B2+B7*B8")],
                        "editaveis": ["B6"], "saida": "B9",
                        "meta": {"tipo": "alvo", "celula": "B9", "min": 0, "max": 6000}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("O ponto de quebra é uma queda de uns 37%. Como apresentar isso ao banco?", "The breaking point is a drop of about 37%. How do you present it to the bank?"), "opcoes": [
                op("Comparar com quedas plausíveis (uma crise forte, uma obra no shopping) e mostrar a reserva ou o corte de custos que aumenta a folga", "Compare with plausible drops (a severe crisis, works at the mall) and show the reserve or cost cuts that widen the slack", True,
                   "Isso. O ponto de quebra só vira argumento quando comparado com choques que podem acontecer.", "Right. The breaking point only becomes an argument when compared with shocks that can happen."),
                op("Dizer que a receita nunca cai tanto: nos últimos meses ela só subiu, e o banco também pode olhar o histórico de vendas", "Say revenue never falls that much: in recent months it has only gone up, and the bank can look at the sales history too", False, "Afirmar sem fonte é exatamente o que o estresse quer evitar.", "Asserting without a source is exactly what stress testing aims to avoid."),
                op("Mostrar só o cenário base", "Show only the base scenario", False, "O banco pediu o estresse para ver além do base.", "The bank asked for stress to see beyond the base.")]},
            "pistas": [P("O caixa depois de 6 meses = caixa inicial + 6 × resultado mensal.", "Cash after 6 months = opening cash + 6 × monthly result."),
                       P("Para o caixa ficar perto de zero, o resultado mensal fica perto de −20 mil: 200.000 × (1 − queda) × 0,4 ≈ 50.000.", "For cash to be near zero, the monthly result is near −20k: 200,000 × (1 − drop) × 0.4 ≈ 50,000."),
                       P("Exemplo resolvido: com queda de 37%, resultado = 200.000 × 0,63 × 0,4 − 70.000 = −19.600; caixa = 120.000 − 117.600 = 2.400. Digite 37.", "Worked example: with a 37% drop, result = 200,000 × 0.63 × 0.4 − 70,000 = −19,600; cash = 120,000 − 117,600 = 2,400. Type 37.")],
            "regra": P("Ponto de quebra = o choque que zera o caixa no prazo. Compare-o com choques plausíveis, com fonte.", "Breaking point = the shock that zeroes cash within the period. Compare it with plausible shocks, with a source."),
        },
        {
            "quem": "fox",
            "pergunta": [P("A política do instituto pede **caixa mínimo de 3 meses de custos fixos**. Com fixos de **R$ 70 mil por mês**, qual o **caixa mínimo**?", "The institute's policy requires **minimum cash of 3 months of fixed costs**. With fixed costs of **R$ 70k a month**, what is **minimum cash**?")],
            "resposta": num(210000, 0.5, [(70000, 0.5, "Esse é um mês. A política pede três.", "That's one month. The policy asks for three."),
                                          (23333.33, 1, "Multiplique, não divida.", "Multiply, don't divide.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Fixos × meses de reserva.", "Fixed costs × months of reserve."),
                       P("70.000 × 3.", "70,000 × 3."),
                       P("Exemplo resolvido: R$ 210.000.", "Worked example: R$ 210,000.")],
            "regra": P("Caixa mínimo é política, escrita no modelo como premissa, e o modelo avisa quando o caixa projetado fica abaixo dela.", "Minimum cash is a policy, written into the model as an assumption, and the model warns when projected cash falls below it."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("O comitê pergunta: qual a diferença entre o Monte Carlo e o teste de estresse?", "The committee asks: what's the difference between Monte Carlo and the stress test?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("Monte Carlo mostra a distribuição do que é provável; o estresse testa um choque severo e plausível para ver se a empresa sobrevive", "Monte Carlo shows the distribution of what's likely; stress tests a severe, plausible shock to see whether the company survives", True,
               "Isso. Um responde “qual a chance?”, o outro “e se acontecer o pior plausível?”. O memorando usa os dois.", "Right. One answers “what's the chance?”, the other “what if the plausible worst happens?”. The memo uses both."),
            op("São a mesma coisa", "They're the same thing", False, "Um olha probabilidades; o outro, sobrevivência num caso extremo.", "One looks at probabilities; the other, survival in an extreme case."),
            op("O estresse é mais preciso: ele calcula a chance exata de cada queda, enquanto o Monte Carlo só sorteia números ao acaso", "Stress testing is more precise: it works out the exact chance of each drop, while Monte Carlo only draws numbers at random", False, "Não se trata de precisão: as perguntas são diferentes.", "It's not about precision: the questions are different.")]},
        "pistas": [P("Qual dos dois sorteia muitos cenários?", "Which of the two draws many scenarios?"),
                   P("Qual escolhe um caso ruim de propósito?", "Which picks a bad case on purpose?"),
                   P("Exemplo resolvido: Monte Carlo = chance de perda; estresse = o caixa aguenta o pior plausível?", "Worked example: Monte Carlo = chance of loss; stress = can cash withstand the plausible worst?")],
        "regra": P("Risco no memorando: cenários, sensibilidade, distribuição (Monte Carlo) e estresse de caixa. Cada um responde uma pergunta.", "Risk in the memo: scenarios, sensitivity, distribution (Monte Carlo) and cash stress. Each answers a question."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Fôlego de caixa é…", "Cash runway is…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Caixa ÷ queima mensal", "Cash ÷ monthly burn", True, "Isso.", "Right."),
                     op("Lucro ÷ receita", "Profit ÷ revenue", False, "Isso é margem.", "That's margin.")]}}],
    "diario": P("Estresse: choque severo e plausível, olhando o caixa mês a mês. Fôlego = caixa ÷ queima. Ponto de quebra = choque que zera o caixa no prazo; compare com choques plausíveis. Caixa mínimo é política escrita no modelo.",
                "Stress: a severe, plausible shock, watching cash month by month. Runway = cash ÷ burn. Breaking point = the shock that zeroes cash within the period; compare with plausible shocks. Minimum cash is a policy written into the model."),
}

MUNDOS = [
    {"numero": "16", "nome": "Scenarios", "tema": P("Base, otimista, adverso e sensibilidade", "Base, upside, downside and sensitivity"),
     "resumo": P("Montar cenários coerentes, achar o ponto de virada e isolar o impacto de cada premissa.", "Build coherent scenarios, find the tipping point and isolate each assumption's impact."),
     "missoes": ["base-otimista-e-adverso", "uma-premissa-por-vez"]},
    {"numero": "17", "nome": "Risk", "tema": P("Probabilidade, Monte Carlo e stress tests", "Probability, Monte Carlo and stress tests"),
     "resumo": P("Ver a distribuição dos resultados e testar se o caixa sobrevive ao pior plausível.", "See the distribution of outcomes and test whether cash survives the plausible worst."),
     "missoes": ["mil-futuros-possiveis", "o-teste-de-estresse"]},
]
MISSOES = [cenarios, sensibilidade, monte_carlo, estresse]
