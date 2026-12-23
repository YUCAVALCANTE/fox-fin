"""Fox.fin · missões dos mundos 14 (Cost of Capital) e 15 (Valuation).

Mesmo formato das missões de gerar_missoes.py. Empresas, taxas e números são fictícios, para ensinar:
nenhuma taxa aqui é dado de mercado nem recomendação de investimento.
"""
from base_missoes import P, op, termo, cel, num, vpl

# ===================================================================================================
# MUNDO 14 · COST OF CAPITAL
# ===================================================================================================
KE_1 = 4 + 1.2 * 5.5
assert abs(KE_1 - 10.6) < 1e-9
KE_BR = 11 + 1.1 * 5.5
KE_DUPLO = KE_BR + 2.5
assert abs(KE_BR - 17.05) < 1e-9
KE_T = 4 + 0.8 * 6
KD_LIQ = 12 * (1 - 0.34)
assert abs(KD_LIQ - 7.92) < 1e-9


def wacc(e, d, ke, kd, t):
    return (e * ke + d * kd * (1 - t)) / (e + d)


assert abs(wacc(600000, 400000, 0.16, 0.12, 0.34) - 0.12768) < 1e-9
assert 0.12 <= wacc(600000, 550000, 0.16, 0.12, 0.34) <= 0.123
assert wacc(600000, 500000, 0.16, 0.12, 0.34) > 0.123 and wacc(600000, 600000, 0.16, 0.12, 0.34) < 0.12
WACC_T = wacc(70, 30, 14, 10, 0.25)
assert abs(WACC_T - 12.05) < 1e-9

capm = {
    "id": "o-preco-do-risco", "mundo": "14", "quem": "fox",
    "titulo": P("O preço do risco", "The price of risk"),
    "seo": {"slug": "capm-custo-de-capital-proprio",
            "titulo": P("CAPM e custo do capital próprio", "CAPM and the cost of equity"),
            "descricao": P("Aprenda o CAPM: taxa livre de risco, beta e prêmio de mercado, quando somar risco país e como não contar o mesmo risco duas vezes.",
                           "Learn CAPM: risk-free rate, beta and market premium, when to add country risk and how not to count the same risk twice.")},
    "abertura": P("A Sala das Taxas tem uma escada de vidro: cada degrau é um risco a mais que o investidor aceita. A Fox sobe dois degraus: “Sócio não empresta de graça. Ele quer o que ganharia sem risco, mais um prêmio por cada degrau que sobe com você”.",
                  "The Rates Room has a glass staircase: each step is one more risk the investor accepts. Fox climbs two steps: “Owners don't lend for free. They want what they'd earn risk-free, plus a premium for each step they climb with you”."),
    "licao": {
        "ideia": [P("O **custo do capital próprio** (Ke) é o retorno que os sócios exigem. O **CAPM** monta essa taxa em degraus: **Ke = taxa livre de risco + beta × prêmio de mercado**.",
                    "The **cost of equity** (Ke) is the return owners require. **CAPM** builds that rate in steps: **Ke = risk-free rate + beta × market premium**."),
                  P("Se a taxa livre de risco vem de outro país (por exemplo, títulos americanos em dólar), soma-se um **risco país** para um negócio no Brasil. Mas se a base já é um título brasileiro, o risco país **já está dentro** dela: somar de novo conta o mesmo risco duas vezes.",
                    "If the risk-free rate comes from another country (for example, US bonds in dollars), a **country risk** is added for a business in Brazil. But if the base is already a Brazilian bond, country risk is **already inside** it: adding it again counts the same risk twice.")],
        "termos": [
            termo("Taxa livre de risco", "Risk-free rate", "O retorno de um título público considerado seguro, na moeda do fluxo.", "The return on a government bond considered safe, in the cash flow's currency.",
                  "O rendimento da aplicação mais segura que você conhece.", "The yield on the safest investment you know."),
            termo("Beta", "Beta", "Quanto o negócio sobe e desce em relação ao mercado. Beta 1 acompanha; acima de 1 oscila mais.", "How much the business moves up and down relative to the market. Beta 1 follows it; above 1 swings more.",
                  "Um barco pequeno sente mais as ondas que um navio.", "A small boat feels the waves more than a ship.",
                  "Beta 1,2 para restaurantes: mais sensíveis à economia.", "Beta 1.2 for restaurants: more sensitive to the economy."),
            termo("Prêmio de mercado", "Market premium", "Quanto, em média, ações rendem acima da taxa livre de risco.", "How much, on average, shares yield above the risk-free rate."),
            termo("Risco país", "Country risk", "Prêmio extra exigido por investir num país com mais incerteza que o da taxa base.", "Extra premium for investing in a country with more uncertainty than the base rate's.",
                  "Cobrar um pouco mais para emprestar a quem mora longe e você conhece pouco.", "Charging a bit more to lend to someone far away you barely know."),
        ],
        "exemplo": {
            "contexto": P("Taxa livre de risco de **5%**, beta de **0,9** e prêmio de mercado de **6%**.", "Risk-free rate **5%**, beta **0.9** and market premium **6%**."),
            "passos": [P("Prêmio do negócio = 0,9 × 6% = **5,4%**.", "Business premium = 0.9 × 6% = **5.4%**."),
                       P("Ke = 5% + 5,4% = **10,4% ao ano**.", "Ke = 5% + 5.4% = **10.4% a year**."),
                       P("Essa taxa está na moeda e no país da taxa livre de risco usada. Fluxo em outra moeda pede outra taxa.", "This rate is in the currency and country of the risk-free rate used. A flow in another currency needs another rate.")],
            "conclusao": P("Cada degrau tem uma fonte e uma data. O comitê pergunta de onde veio cada um, não só o resultado.", "Each step has a source and a date. The committee asks where each one came from, not just the result."),
        },
        "confira": {
            "pergunta": P("Beta de 1,5 quer dizer que o negócio…", "A beta of 1.5 means the business…"),
            "opcoes": [op("Oscila mais que o mercado e exige prêmio maior", "Swings more than the market and requires a higher premium", True, "Isso: 1,5 × o prêmio de mercado.", "Right: 1.5 × the market premium."),
                       op("Rende 1,5% ao ano", "Yields 1.5% a year", False, "Beta não é taxa: é um multiplicador do prêmio.", "Beta isn't a rate: it's a multiplier of the premium."),
                       op("É menos arriscado que o mercado", "Is less risky than the market", False, "Abaixo de 1 seria menos sensível; 1,5 é mais.", "Below 1 would be less sensitive; 1.5 is more.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Num caso em dólar, a taxa livre de risco é **4%**, o beta de um restaurante é **1,2** e o prêmio de mercado é **5,5%**. Qual o **Ke**?", "In a dollar case, the risk-free rate is **4%**, a restaurant's beta is **1.2** and the market premium is **5.5%**. What is **Ke**?")],
            "resposta": num(KE_1, 0.01, [(9.5, 0.01, "Faltou multiplicar o prêmio pelo beta.", "The premium still needs multiplying by beta."),
                                         (11.2, 0.01, "O beta multiplica só o prêmio, não a taxa livre de risco.", "Beta multiplies only the premium, not the risk-free rate.")], casas=2, unidade=("% ao ano", "% a year")),
            "pistas": [P("Primeiro o prêmio do negócio: beta × prêmio de mercado.", "First the business premium: beta × market premium."),
                       P("Depois some a taxa livre de risco.", "Then add the risk-free rate."),
                       P("Exemplo resolvido: 1,2 × 5,5% = 6,6%; 4% + 6,6% = 10,6%.", "Worked example: 1.2 × 5.5% = 6.6%; 4% + 6.6% = 10.6%.")],
            "regra": P("CAPM: Ke = taxa livre de risco + beta × prêmio de mercado, tudo na moeda do fluxo.", "CAPM: Ke = risk-free rate + beta × market premium, all in the cash flow's currency."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Para a praça no Brasil, peguei a taxa do título público em reais (11%) e, para não esquecer o risco do país, somei o risco país de 2,5%. Deu Ke de quase 20%!", "For the Brazilian food court, I took the government bond rate in reais (11%) and, so as not to forget the country's risk, added 2.5% country risk. Ke came to almost 20%!")],
            "previsao": {"pergunta": P("O título público brasileiro em reais já embute o risco do Brasil?", "Does the Brazilian government bond in reais already include Brazil's risk?"),
                         "opcoes": [P("Sim", "Yes"), P("Não", "No")], "certa": 0,
                         "explica": P("Sim: a taxa do título brasileiro já paga o risco de emprestar ao Brasil (e a inflação em reais). Somar o risco país de novo conta o mesmo risco duas vezes.", "Yes: the Brazilian bond rate already pays for the risk of lending to Brazil (and inflation in reais). Adding country risk again counts the same risk twice.")},
            "bancada": {"tipo": "planilha", "titulo": P("Ke da Praça Aurora em reais (modelo do Tino)", "Praça Aurora's Ke in reais (Tino's model)"),
                        "instrucao": P("Selecione a célula que conta um risco duas vezes e confirme.", "Select the cell that counts a risk twice and confirm."),
                        "mostrarFormulas": True,
                        "celulas": [cel("B2", "Taxa livre de risco: título público em R$", "Risk-free rate: government bond in R$", 0.11, fmt="pct"),
                                    cel("B3", "Beta do setor", "Sector beta", 1.1, fmt="num"), cel("B4", "Prêmio de mercado", "Market premium", 0.055, fmt="pct"),
                                    cel("B5", "Risco país (spread sobre títulos americanos)", "Country risk (spread over US bonds)", 0.025, fmt="pct"),
                                    cel("B6", "Prêmio do negócio", "Business premium", formula="=B3*B4", fmt="pct"),
                                    cel("B7", "Ke em reais", "Ke in reais", formula="=B2+B6+B5", fmt="pct")],
                        "meta": {"tipo": "clicar", "certa": "B7", "fbs": {
                            "B6": P("Beta × prêmio está certo.", "Beta × premium is right."),
                            "B5": P("O número do risco país pode estar certo. O problema é onde ele é usado.", "The country-risk number may be right. The problem is where it's used."),
                            "B2": P("Uma taxa base em reais é uma boa escolha para um fluxo em reais.", "A base rate in reais is a good choice for a flow in reais.")}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Ligue “Mostrar fórmulas”: quais células entram no Ke?", "Turn on “Show formulas”: which cells go into Ke?"),
                       P("O risco país mede o spread sobre títulos americanos. A base aqui já é brasileira.", "Country risk measures the spread over US bonds. The base here is already Brazilian."),
                       P("Exemplo resolvido: B7 soma B5 sem precisar. Com base brasileira, Ke = B2 + B6.", "Worked example: B7 adds B5 needlessly. With a Brazilian base, Ke = B2 + B6.")],
            "concluir": P("Risco país só entra quando a base é de outro país, como títulos americanos.", "Country risk only goes in when the base is from another country, like US bonds."),
            "regra": P("Não duplique risco: com taxa base local, o risco país já está nela; com base americana, soma-se o risco país.", "Don't double-count risk: with a local base rate, country risk is already in it; with a US base, add country risk."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Então, com a base brasileira de **11%**, beta de **1,1** e prêmio de **5,5%**, qual o **Ke em reais**?", "So, with the **11%** Brazilian base, beta **1.1** and **5.5%** premium, what is **Ke in reais**?")],
            "resposta": num(KE_BR, 0.01, [(KE_DUPLO, 0.01, "Esse soma o risco país de novo. A base brasileira já tem ele.", "That adds country risk again. The Brazilian base already includes it."),
                                          (16.5, 0.01, "Faltou o beta: 1,1 × 5,5%.", "Beta is missing: 1.1 × 5.5%.")], casas=2, unidade=("% ao ano", "% a year")),
            "pistas": [P("Ke = base + beta × prêmio.", "Ke = base + beta × premium."),
                       P("11% + 1,1 × 5,5%.", "11% + 1.1 × 5.5%."),
                       P("Exemplo resolvido: 1,1 × 5,5% = 6,05%; 11% + 6,05% = 17,05%.", "Worked example: 1.1 × 5.5% = 6.05%; 11% + 6.05% = 17.05%.")],
            "regra": P("Uma taxa em reais nominais serve para fluxos em reais nominais. Taxa e fluxo na mesma moeda e na mesma base (nominal ou real).", "A rate in nominal reais suits flows in nominal reais. Rate and flow in the same currency and the same basis (nominal or real)."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: uma lavanderia em euros, com taxa livre de risco de **4%**, beta de **0,8** e prêmio de mercado de **6%**. Qual o **Ke**?", "Committee case: a laundromat in euros, with a **4%** risk-free rate, beta **0.8** and **6%** market premium. What is **Ke**?")],
        "resposta": num(KE_T, 0.01, [(10, 0.01, "Beta abaixo de 1 reduz o prêmio: 0,8 × 6%.", "A beta below 1 reduces the premium: 0.8 × 6%."),
                                     (3.2, 0.01, "Faltou somar a taxa livre de risco.", "The risk-free rate still needs adding.")], casas=2, unidade=("% ao ano", "% a year")),
        "pistas": [P("Mesma fórmula, outro mercado.", "Same formula, another market."),
                   P("4% + 0,8 × 6%.", "4% + 0.8 × 6%."),
                   P("Exemplo resolvido: 0,8 × 6% = 4,8%; 4% + 4,8% = 8,8%.", "Worked example: 0.8 × 6% = 4.8%; 4% + 4.8% = 8.8%.")],
        "regra": P("Cada mercado tem sua taxa base, seu prêmio e sua data. O método é o mesmo; as premissas não.", "Each market has its own base rate, premium and date. The method is the same; the assumptions aren't."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Com taxa livre de risco de um título brasileiro em reais, o risco país…", "With a risk-free rate from a Brazilian bond in reais, country risk…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Já está dentro da base: não se soma de novo", "Is already inside the base: don't add it again", True, "Isso: somar duplicaria o risco.", "Right: adding it would double the risk."),
                     op("Precisa ser somado sempre, qualquer que seja a base", "Must always be added on top, whatever the base rate is", False, "Só quando a base é de outro país.", "Only when the base is from another country.")]}}],
    "diario": P("CAPM: Ke = taxa livre de risco + beta × prêmio de mercado. Risco país só se soma a uma base de outro país; com base local, já está dentro. Taxa e fluxo na mesma moeda e na mesma base. Cada degrau com fonte e data.",
                "CAPM: Ke = risk-free rate + beta × market premium. Country risk is only added to a foreign base; with a local base, it's already inside. Rate and flow in the same currency and basis. Each step with a source and a date."),
}

# ---------------------------------------------------------------------------------------------------
wacc_m = {
    "id": "a-taxa-da-empresa", "mundo": "14", "quem": "vera",
    "titulo": P("A taxa da empresa", "The company's rate"),
    "seo": {"slug": "wacc-custo-medio-ponderado-de-capital",
            "titulo": P("WACC: custo médio ponderado de capital", "WACC: weighted average cost of capital"),
            "descricao": P("Aprenda a calcular o WACC: pesos de dívida e equity, custo da dívida depois do imposto, e por que a taxa precisa combinar com o fluxo descontado.",
                           "Learn to work out WACC: debt and equity weights, after-tax cost of debt, and why the rate must match the cash flow being discounted.")},
    "abertura": P("A Vera põe dois potes na mesa da Sala das Taxas: um cheio de moedas do banco, outro de moedas dos sócios. “A empresa usa dinheiro dos dois. A taxa para avaliar a empresa inteira é a média do que cada pote custa, pesada pelo tamanho de cada um”.",
                  "Vera puts two jars on the Rates Room table: one full of bank coins, the other of owners' coins. “The company uses money from both. The rate to value the whole company is the average of what each jar costs, weighted by its size”."),
    "licao": {
        "ideia": [P("O **WACC** é o custo médio do dinheiro da empresa: **WACC = E/(D+E) × Ke + D/(D+E) × Kd × (1 − imposto)**. A dívida entra **depois do imposto**, porque os juros reduzem o imposto a pagar.",
                    "**WACC** is the average cost of the company's money: **WACC = E/(D+E) × Ke + D/(D+E) × Kd × (1 − tax)**. Debt goes in **after tax**, because interest reduces the tax payable."),
                  P("O WACC desconta o **fluxo de caixa livre da empresa** (FCFF), que é **antes dos juros**. Pôr os juros no fluxo e ainda descontar pelo WACC conta a dívida duas vezes. E a taxa tem que estar na mesma moeda e base (nominal ou real) do fluxo.",
                    "WACC discounts **free cash flow to the firm** (FCFF), which is **before interest**. Putting interest in the flow and still discounting at WACC counts debt twice. And the rate must be in the same currency and basis (nominal or real) as the flow.")],
        "termos": [
            termo("WACC", "WACC", "Custo médio ponderado do capital: equity e dívida, pesados pela participação de cada um.", "Weighted average cost of capital: equity and debt, weighted by each one's share.",
                  "O juro médio de quem paga parte da casa com poupança e parte com financiamento.", "The average rate for someone who pays for a house partly with savings and partly with a mortgage."),
            termo("Kd depois do imposto", "After-tax cost of debt", "Juros da dívida × (1 − alíquota), porque os juros abatem o imposto.", "Debt interest × (1 − tax rate), because interest reduces tax.",
                  "Um desconto no imposto que torna o empréstimo mais barato do que parece.", "A tax break that makes the loan cheaper than it looks.",
                  "12% × (1 − 34%) = 7,92%.", "12% × (1 − 34%) = 7.92%."),
            termo("FCFF", "FCFF", "Fluxo de caixa livre da empresa, antes de pagar juros e dívida: o que sobra para todos os financiadores.", "Free cash flow to the firm, before paying interest and debt: what's left for all funders."),
        ],
        "exemplo": {
            "contexto": P("Uma empresa vale **R$ 800 mil** de equity e tem **R$ 200 mil** de dívida. Ke de **15%**, Kd de **10%**, imposto de **30%**.", "A company has **R$ 800k** of equity and **R$ 200k** of debt. Ke **15%**, Kd **10%**, tax **30%**."),
            "passos": [P("Pesos: equity 80%, dívida 20%.", "Weights: equity 80%, debt 20%."),
                       P("Kd depois do imposto = 10% × 0,7 = **7%**.", "After-tax Kd = 10% × 0.7 = **7%**."),
                       P("WACC = 0,8 × 15% + 0,2 × 7% = 12% + 1,4% = **13,4%**.", "WACC = 0.8 × 15% + 0.2 × 7% = 12% + 1.4% = **13.4%**.")],
            "conclusao": P("O WACC fica entre o Ke e o Kd líquido, mais perto de quem pesa mais.", "WACC sits between Ke and after-tax Kd, closer to whichever weighs more."),
        },
        "confira": {
            "pergunta": P("O WACC desconta qual fluxo?", "Which flow does WACC discount?"),
            "opcoes": [op("O fluxo livre da empresa, antes dos juros", "Free cash flow to the firm, before interest", True, "Isso: os juros já estão na taxa.", "Right: interest is already in the rate."),
                       op("O fluxo que sobra para os sócios depois de pagar juros e dívida", "The flow left for the partners after paying interest and debt", False, "Esse é o fluxo do acionista, descontado pelo Ke.", "That's the equity flow, discounted at Ke."),
                       op("O lucro da DRE", "Income-statement profit", False, "Lucro não é caixa.", "Profit is not cash.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("O empréstimo da Praça Aurora custa **12% ao ano** e a alíquota de imposto do caso é **34%**. Qual o **custo da dívida depois do imposto**?", "Praça Aurora's loan costs **12% a year** and the case's tax rate is **34%**. What is the **after-tax cost of debt**?")],
            "resposta": num(KD_LIQ, 0.01, [(12, 0.01, "Esse é o custo antes do imposto. Os juros abatem o imposto.", "That's the pre-tax cost. Interest reduces tax."),
                                           (4.08, 0.01, "Esse é o benefício do imposto. O custo líquido é o que sobra: 12% × 0,66.", "That's the tax benefit. The net cost is what's left: 12% × 0.66.")], casas=2, unidade=("% ao ano", "% a year")),
            "pistas": [P("Cada real de juros economiza 34 centavos de imposto.", "Each real of interest saves 34 cents of tax."),
                       P("Kd × (1 − imposto).", "Kd × (1 − tax)."),
                       P("Exemplo resolvido: 12% × 0,66 = 7,92%.", "Worked example: 12% × 0.66 = 7.92%.")],
            "regra": P("Custo da dívida no WACC = Kd × (1 − alíquota). A alíquota é do caso e da data, nunca uma regra universal.", "Cost of debt in WACC = Kd × (1 − tax rate). The tax rate belongs to the case and date, never a universal rule."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Descobri como baixar o WACC: é só pegar mais dívida, que é mais barata! Vou pôr bastante.", "I found how to lower WACC: just take more debt, which is cheaper! I'll put in lots.")],
            "previsao": {"pergunta": P("Na fórmula, mais dívida baixa o WACC. Na vida real, o que acontece com Ke e Kd quando a dívida cresce muito?", "In the formula, more debt lowers WACC. In real life, what happens to Ke and Kd when debt grows a lot?"),
                         "opcoes": [P("Ficam iguais", "They stay the same"), P("Sobem, porque o risco aumenta", "They rise, because risk increases"), P("Caem", "They fall")], "certa": 1,
                         "explica": P("Mais dívida deixa sócios e bancos mais expostos: os dois cobram mais. A fórmula com Ke e Kd fixos exagera o ganho.", "More debt leaves owners and banks more exposed: both charge more. The formula with fixed Ke and Kd overstates the gain.")},
            "bancada": {"tipo": "planilha", "titulo": P("WACC da Praça Aurora", "Praça Aurora's WACC"),
                        "instrucao": P("Mude **só a dívida** até o WACC ficar entre 12,0% e 12,3%, para ver quanto de dívida isso pede.", "Change **only debt** until WACC is between 12.0% and 12.3%, to see how much debt that takes."),
                        "celulas": [cel("B2", "Equity (valor dos sócios)", "Equity (owners' value)", 600000), cel("B3", "Dívida", "Debt", 400000),
                                    cel("B4", "Ke", "Ke", 0.16, fmt="pct"), cel("B5", "Kd antes do imposto", "Pre-tax Kd", 0.12, fmt="pct"), cel("B6", "Alíquota de imposto", "Tax rate", 0.34, fmt="pct"),
                                    cel("B7", "Peso do equity", "Equity weight", formula="=B2/(B2+B3)", fmt="pct"),
                                    cel("B8", "Peso da dívida", "Debt weight", formula="=B3/(B2+B3)", fmt="pct"),
                                    cel("B9", "WACC", "WACC", formula="=B7*B4+B8*B5*(1-B6)", fmt="pct")],
                        "editaveis": ["B3"], "saida": "B9",
                        "meta": {"tipo": "alvo", "celula": "B9", "min": 0.12, "max": 0.123}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("A dívida quase igualou o equity para cortar meio ponto do WACC. O que você diz ao Tino?", "Debt almost matched equity to cut half a point off WACC. What do you tell Tino?"), "opcoes": [
                op("Com mais dívida, Ke e Kd deveriam subir; o modelo precisa refletir o risco novo, e os covenants também limitam", "With more debt, Ke and Kd should rise; the model must reflect the new risk, and covenants also limit it", True,
                   "Isso. O WACC não é um botão: mudar a estrutura muda o custo de cada parte.", "Right. WACC isn't a button: changing the structure changes each part's cost."),
                op("Ótimo: quanto mais dívida, melhor, porque ela custa menos que o equity e o Ke fica parado do mesmo jeito", "Great: the more debt, the better, because it costs less than equity and Ke stays the same all along", False, "Até o banco cobrar mais, o covenant estourar e o sócio exigir mais retorno.", "Until the bank charges more, the covenant breaks and the owners demand more return."),
                op("O WACC não muda com a dívida", "WACC doesn't change with debt", False, "Na fórmula muda, sim; o cuidado é com as premissas que deveriam mudar junto.", "In the formula it does; the care is with the assumptions that should change along with it.")]},
            "pistas": [P("O WACC cai conforme a dívida, mais barata, pesa mais.", "WACC falls as cheaper debt weighs more."),
                       P("Experimente entre 510 mil e 580 mil de dívida.", "Try between 510k and 580k of debt."),
                       P("Exemplo resolvido: com 550.000 de dívida, WACC ≈ 12,14%. Digite 550000.", "Worked example: with 550,000 of debt, WACC ≈ 12.14%. Type 550000.")],
            "regra": P("WACC = E/(D+E) × Ke + D/(D+E) × Kd × (1 − t). Mais dívida baixa o WACC na conta, mas aumenta Ke e Kd na vida real.", "WACC = E/(D+E) × Ke + D/(D+E) × Kd × (1 − t). More debt lowers WACC on paper, but raises Ke and Kd in real life."),
        },
        {
            "quem": "fox",
            "pergunta": [P("O Tino montou o fluxo da praça em **reais nominais**, depois de pagar os **juros** do empréstimo, e descontou pelo **WACC em dólar real**. Quantos problemas há?", "Tino built the food court's flow in **nominal reais**, after paying loan **interest**, and discounted it at a **real dollar WACC**. How many problems are there?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Três: juros no fluxo descontado pelo WACC, moeda diferente e nominal contra real", "Three: interest in a flow discounted at WACC, different currency and nominal against real", True,
                   "Isso. O fluxo do WACC é antes dos juros, e taxa e fluxo precisam estar na mesma moeda e na mesma base.", "Right. The WACC flow is before interest, and rate and flow must be in the same currency and basis."),
                op("Um: só a moeda", "One: just the currency", False, "Também há juros contados duas vezes e mistura de nominal com real.", "There's also interest counted twice and nominal mixed with real."),
                op("Nenhum: WACC serve para qualquer fluxo, desde que a taxa seja anual e a conta feche", "None: WACC works for any flow, as long as the rate is annual and the calculation adds up", False, "Cada taxa casa com um tipo de fluxo.", "Each rate matches one kind of flow.")]},
            "pistas": [P("O WACC já cobra os juros da dívida. O fluxo deveria tê-los?", "WACC already charges debt interest. Should the flow include it?"),
                       P("Reais com dólar? Nominal com real?", "Reais with dollars? Nominal with real?"),
                       P("Exemplo resolvido: tire os juros do fluxo (FCFF) e use um WACC em reais nominais, ou converta o fluxo para dólar real.", "Worked example: remove interest from the flow (FCFF) and use a WACC in nominal reais, or convert the flow to real dollars.")],
            "regra": P("Taxa e fluxo combinam: FCFF com WACC, fluxo do acionista com Ke; mesma moeda; nominal com nominal, real com real.", "Rate and flow match: FCFF with WACC, equity flow with Ke; same currency; nominal with nominal, real with real."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: **70%** equity a **14%**, **30%** dívida a **10%** antes do imposto, alíquota de **25%**. Qual o **WACC**?", "Committee case: **70%** equity at **14%**, **30%** debt at **10%** pre-tax, **25%** tax rate. What is **WACC**?")],
        "resposta": num(WACC_T, 0.01, [(12.8, 0.01, "Faltou o imposto na dívida: 10% × 0,75.", "Tax on debt is missing: 10% × 0.75."),
                                       (12, 0.01, "Média simples não serve: pese pelos 70% e 30%.", "A simple average won't do: weight by 70% and 30%.")], casas=2, unidade=("% ao ano", "% a year")),
        "pistas": [P("Kd líquido = 10% × (1 − 25%).", "After-tax Kd = 10% × (1 − 25%)."),
                   P("0,7 × 14% + 0,3 × 7,5%.", "0.7 × 14% + 0.3 × 7.5%."),
                   P("Exemplo resolvido: 9,8% + 2,25% = 12,05%.", "Worked example: 9.8% + 2.25% = 12.05%.")],
        "regra": P("WACC é média ponderada pelos valores de mercado de equity e dívida, com a dívida depois do imposto.", "WACC is a weighted average by the market values of equity and debt, with debt after tax."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("O fluxo descontado pelo WACC deve incluir os juros da dívida?", "Should the flow discounted at WACC include debt interest?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Não: o WACC já cobra a dívida; o fluxo é antes dos juros", "No: WACC already charges for debt; the flow is before interest", True, "Isso: senão a dívida conta duas vezes.", "Right: otherwise debt counts twice."),
                     op("Sim: juros são uma saída de caixa, então precisam aparecer no fluxo", "Yes: interest is a cash outflow, so it has to appear in the flow", False, "São, mas já estão na taxa.", "It is, but it's already in the rate.")]}}],
    "diario": P("WACC = E/(D+E) × Ke + D/(D+E) × Kd × (1 − t). Desconta o FCFF, antes dos juros. Taxa e fluxo na mesma moeda e base. Mais dívida baixa o WACC na conta, mas sobe Ke e Kd na vida real.",
                "WACC = E/(D+E) × Ke + D/(D+E) × Kd × (1 − t). It discounts FCFF, before interest. Rate and flow in the same currency and basis. More debt lowers WACC on paper but raises Ke and Kd in real life."),
}

# ===================================================================================================
# MUNDO 15 · VALUATION
# ===================================================================================================
# Rota Fresca em reais nominais: WACC de 15% (acima da taxa livre de risco de 11% do Mundo 14) e g de 5%
TV_1 = 100000 * 1.05 / (0.15 - 0.05)
assert abs(TV_1 - 1050000) < 1e-6
TV5 = 110000 * 1.05 / 0.10
FCFF = [0, 80000, 90000, 100000, 105000, round(110000 + TV5)]
EV = vpl(0.15, FCFF)
PCT_TV = TV5 / 1.15 ** 5 / EV * 100
assert 64 < PCT_TV < 65
TV_T = 50000 * 1.02 / 0.08
assert abs(TV_T - 637500) < 1e-6

dcf = {
    "id": "o-valor-do-futuro", "mundo": "15", "quem": "fox",
    "titulo": P("O valor do futuro", "The value of the future"),
    "seo": {"slug": "dcf-fluxo-de-caixa-descontado-valuation",
            "titulo": P("DCF e valor terminal: aula grátis", "DCF and terminal value: free lesson"),
            "descricao": P("Aprenda a avaliar uma empresa por fluxo de caixa descontado: projeção explícita, valor terminal pelo crescimento perpétuo e o peso do terminal no valor.",
                           "Learn to value a company by discounted cash flow: explicit projection, terminal value by perpetual growth and the terminal value's weight in the total.")},
    "abertura": P("O Gabinete de Valuation tem uma janela comprida que dá para a cidade. A Fox aponta o horizonte: “Cinco anos a gente projeta com cuidado. Depois disso, a empresa continua existindo, e esse depois costuma valer mais que os cinco anos juntos”.",
                  "The Valuation Office has a long window onto the city. Fox points to the horizon: “Five years we project carefully. After that, the company keeps existing, and that after often outweighs the five years put together”."),
    "licao": {
        "ideia": [P("No **DCF**, o valor da empresa (**EV**) é o valor presente dos fluxos de caixa livres projetados mais o valor presente do **valor terminal**, que resume tudo o que vem depois do horizonte.",
                    "In a **DCF**, the company's value (**EV**) is the present value of projected free cash flows plus the present value of the **terminal value**, which sums up everything after the horizon."),
                  P("O jeito mais comum é o **crescimento perpétuo**: **TV = FCF do ano seguinte ÷ (WACC − g)**. O g precisa ficar abaixo do WACC e, no longo prazo, perto do crescimento da economia. Pequenas mudanças em g mexem muito no valor.",
                    "The most common way is **perpetual growth**: **TV = next year's FCF ÷ (WACC − g)**. g must stay below WACC and, in the long run, close to the economy's growth. Small changes in g move the value a lot.")],
        "termos": [
            termo("Valor da empresa (EV)", "Enterprise value (EV)", "Valor da operação inteira, para todos os financiadores (sócios e credores).", "The value of the whole operation, for all funders (owners and lenders)."),
            termo("Valor terminal", "Terminal value", "O valor, no fim do horizonte, de todos os fluxos depois dele.", "The value, at the end of the horizon, of all flows after it.",
                  "Quanto vale um pomar que continua dando frutas depois que você para de contar.", "What an orchard is worth that keeps bearing fruit after you stop counting."),
            termo("Crescimento perpétuo (g)", "Perpetual growth (g)", "Taxa a que os fluxos crescem para sempre depois do horizonte.", "The rate at which flows grow forever after the horizon.",
                  "Uma árvore adulta: cresce, mas devagar.", "A grown tree: it grows, but slowly."),
        ],
        "exemplo": {
            "contexto": P("Numa empresa americana, com tudo em dólares, o FCF do último ano projetado é **US$ 50 mil**. WACC de **12%** e g de **2%**.", "For a US company, with everything in dollars, the last projected year's FCF is **US$ 50k**. WACC **12%** and g **2%**."),
            "passos": [P("FCF do ano seguinte = 50.000 × 1,02 = **US$ 51.000**.", "Next year's FCF = 50,000 × 1.02 = **US$ 51,000**."),
                       P("TV = 51.000 ÷ (12% − 2%) = **US$ 510.000**, no fim do horizonte.", "TV = 51,000 ÷ (12% − 2%) = **US$ 510,000**, at the end of the horizon."),
                       P("Esse valor ainda precisa ser trazido a hoje, como o fluxo do último ano.", "That value still has to be brought to today, like the last year's flow.")],
            "conclusao": P("Com g de 3% em vez de 2%, o TV iria a 51.500 ÷ 9% ≈ US$ 572 mil: 12% a mais por um ponto de crescimento.", "With g at 3% instead of 2%, TV would go to 51,500 ÷ 9% ≈ US$ 572k: 12% more for one point of growth."),
        },
        "confira": {
            "pergunta": P("No crescimento perpétuo, o g precisa ser…", "In perpetual growth, g must be…"),
            "opcoes": [op("Menor que o WACC", "Lower than WACC", True, "Isso: senão a fórmula dá infinito ou negativo.", "Right: otherwise the formula gives infinity or a negative number."),
                       op("Igual ao crescimento dos primeiros anos", "Equal to the first years' growth", False, "Crescimento alto não dura para sempre.", "High growth doesn't last forever."),
                       op("Maior que o WACC", "Higher than WACC", False, "Aí o denominador fica negativo.", "Then the denominator turns negative.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("A Rota Fresca tem FCF de **R$ 100 mil** no ano 5. Em reais nominais, com WACC de **15%** e g de **5%**, qual o **valor terminal** no fim do ano 5?", "Rota Fresca has **R$ 100k** FCF in year 5. In nominal reais, with **15%** WACC and **5%** g, what is the **terminal value** at the end of year 5?")],
            "resposta": num(TV_1, 1, [(1000000, 1, "Faltou crescer o fluxo um ano: use o FCF do ano 6 (100.000 × 1,05).", "You need to grow the flow one year: use year-6 FCF (100,000 × 1.05)."),
                                      (666666.67, 1, "Você dividiu só pelo WACC. Tire o crescimento: 15% − 5%.", "You divided by WACC only. Subtract growth: 15% − 5%.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("O TV usa o fluxo do ano seguinte ao horizonte.", "TV uses the flow for the year after the horizon."),
                       P("FCF₆ = 100.000 × 1,05; divida por (15% − 5%).", "FCF₆ = 100,000 × 1.05; divide by (15% − 5%)."),
                       P("Exemplo resolvido: 105.000 ÷ 0,10 = R$ 1.050.000.", "Worked example: 105,000 ÷ 0.10 = R$ 1,050,000.")],
            "regra": P("Valor terminal = FCF do ano seguinte ÷ (WACC − g), com g abaixo do WACC.", "Terminal value = next year's FCF ÷ (WACC − g), with g below WACC."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Projetei cinco anos da Rota Fresca com todo o capricho: R$ 80, 90, 100, 105 e 110 mil. O valor terminal é só um detalhe no fim, né?", "I projected Rota Fresca's five years with great care: R$ 80, 90, 100, 105 and 110k. The terminal value is just a detail at the end, right?")],
            "previsao": {"pergunta": P("Com WACC de 15% e g de 5%, quanto do EV vem do valor terminal?", "With 15% WACC and 5% g, how much of EV comes from the terminal value?"),
                         "opcoes": [P("Uns 20%", "About 20%"), P("Uns 45%", "About 45%"), P("Uns 65%", "About 65%")], "certa": 2,
                         "explica": P("O terminal de uns R$ 1,16 milhão, trazido a hoje, vale perto de R$ 574 mil num EV de R$ 892 mil: uns 64%. O “detalhe” é quase dois terços do valor.", "The terminal of about R$ 1.16 million, brought to today, is worth nearly R$ 574k in an EV of R$ 892k: about 64%. The “detail” is almost two thirds of the value.")},
            "bancada": {"tipo": "fluxo", "fluxos": FCFF, "taxa": 15, "taxaMax": 20, "passo": 0.5, "periodo": P("ano", "year"), "editavel": False,
                        "titulo": P("DCF da Rota Fresca (o último fluxo inclui o valor terminal)", "Rota Fresca DCF (the last flow includes the terminal value)")},
            "resposta": num(PCT_TV, 0.5, [(TV5 / EV * 100, 1, "Você usou o terminal sem descontar. Traga-o a hoje, como o fluxo do ano 5.", "You used the terminal undiscounted. Bring it to today, like the year-5 flow.")],
                            casas=1, unidade=("% do EV", "% of EV"), pergunta=("Que **porcentagem do EV** vem do valor terminal? (Terminal no ano 5 = 110.000 × 1,05 ÷ 10% = R$ 1.155.000.)", "What **percentage of EV** comes from the terminal value? (Terminal in year 5 = 110,000 × 1.05 ÷ 10% = R$ 1,155,000.)")),
            "pistas": [P("Na tabela da bancada, o valor presente do ano 5 tem o fluxo do ano e o terminal juntos.", "In the workbench table, year 5's present value has the year's flow and the terminal together."),
                       P("Valor presente do terminal = 1.155.000 ÷ 1,15⁵. Divida pelo VPL total (o EV).", "Terminal present value = 1,155,000 ÷ 1.15⁵. Divide by the total NPV (the EV)."),
                       P("Exemplo resolvido: 1.155.000 ÷ 2,0114 ≈ 574.200; ÷ EV de ≈ 892.300 ≈ 64,4%.", "Worked example: 1,155,000 ÷ 2.0114 ≈ 574,200; ÷ EV of ≈ 892,300 ≈ 64.4%.")],
            "regra": P("O valor terminal costuma ser a maior parte do DCF. As premissas dele (g e WACC) pedem mais justificativa, não menos.", "The terminal value is usually most of a DCF. Its assumptions (g and WACC) call for more justification, not less."),
        },
        {
            "quem": "vera",
            "pergunta": [P("O Tino gostou e pôs **g de 16%**, maior até que o crescimento dos primeiros anos, com WACC de **15%**. O que acontece?", "Tino liked it and set **g at 16%**, even higher than the early years' growth, with a **15%** WACC. What happens?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("A fórmula quebra (g acima do WACC); e nenhuma empresa cresce acima da economia para sempre", "The formula breaks (g above WACC); and no company outgrows the economy forever", True,
                   "Isso. O g perpétuo fica perto do crescimento de longo prazo da economia, na mesma moeda e base do fluxo.", "Right. Perpetual g stays near the economy's long-run growth, in the flow's currency and basis."),
                op("O valor fica muito alto, mas é válido: empresas boas crescem acima da economia todos os anos", "The value gets very high, but it's valid: good companies outgrow the economy every single year", False, "Com g > WACC o denominador é negativo: o valor não tem sentido.", "With g > WACC the denominator is negative: the value is meaningless."),
                op("Nada muda: g não importa", "Nothing changes: g doesn't matter", False, "g é a premissa mais sensível do terminal.", "g is the terminal's most sensitive assumption.")]},
            "pistas": [P("Quanto dá WACC − g?", "What is WACC − g?"),
                       P("Uma empresa que cresce mais que a economia para sempre acabaria maior que a economia.", "A company growing faster than the economy forever would end up bigger than the economy."),
                       P("Exemplo resolvido: 15% − 16% = −1%: o TV dá negativo. Use um g de longo prazo. Em reais nominais, algo perto da inflação de longo prazo mais um crescimento real modesto (aqui, 5%); 2% a 4% costuma servir para fluxos em dólar.", "Worked example: 15% − 16% = −1%: TV turns negative. Use a long-run g. In nominal reais, something near long-run inflation plus modest real growth (here, 5%); 2% to 4% usually suits dollar flows.")],
            "regra": P("g perpétuo < WACC, e perto do crescimento de longo prazo da economia. Crescimento alto fica na projeção explícita.", "Perpetual g < WACC, and near the economy's long-run growth. High growth stays in the explicit projection."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê, uma empresa americana em dólares: o FCF do último ano é **US$ 50 mil**, WACC de **10%** e g de **2%**. Qual o **valor terminal**?", "Committee case, a US company in dollars: the last year's FCF is **US$ 50k**, WACC **10%** and g **2%**. What is the **terminal value**?")],
        "resposta": num(TV_T, 1, [(625000, 1, "Faltou crescer um ano: 50.000 × 1,02.", "You need to grow one year: 50,000 × 1.02."),
                                  (500000, 1, "Você dividiu só pelo WACC. Use 10% − 2%.", "You divided by WACC only. Use 10% − 2%.")], casas=0, unidade=("US$", "US$")),
        "pistas": [P("FCF do ano seguinte ÷ (WACC − g).", "Next year's FCF ÷ (WACC − g)."),
                   P("51.000 ÷ 8%.", "51,000 ÷ 8%."),
                   P("Exemplo resolvido: 51.000 ÷ 0,08 = US$ 637.500.", "Worked example: 51,000 ÷ 0.08 = US$ 637,500.")],
        "regra": P("A mesma fórmula serve em qualquer mercado; WACC e g é que mudam com a moeda e o país.", "The same formula works in any market; WACC and g change with the currency and country."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Num DCF típico, o valor terminal costuma ser…", "In a typical DCF, the terminal value is usually…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("A maior parte do valor", "Most of the value", True, "Isso: por isso g e WACC pedem justificativa.", "Right: that's why g and WACC need justifying."),
                     op("Um detalhe pequeno", "A small detail", False, "Muitas vezes passa de metade do EV.", "It often exceeds half of EV.")]}}],
    "diario": P("EV = valor presente dos FCFs projetados + valor presente do terminal. TV = FCF do ano seguinte ÷ (WACC − g), com g < WACC e perto da economia no longo prazo. O terminal costuma ser a maior parte do valor: justifique g e WACC.",
                "EV = present value of projected FCFs + present value of the terminal. TV = next year's FCF ÷ (WACC − g), with g < WACC and near the economy's long-run growth. The terminal is usually most of the value: justify g and WACC."),
}

# ---------------------------------------------------------------------------------------------------
EV_M = 7 * 2000000
EQ_M = EV_M - (4000000 - 1500000)
assert EV_M == 14000000 and EQ_M == 11500000
assert EV_M + (4000000 - 1500000) == 16500000

multiplos = {
    "id": "multiplos-e-a-ponte", "mundo": "15", "quem": "vera",
    "titulo": P("Múltiplos e a ponte", "Multiples and the bridge"),
    "seo": {"slug": "ev-ebitda-multiplos-e-equity-value",
            "titulo": P("Múltiplos e ponte EV para equity", "Multiples and the EV-to-equity bridge"),
            "descricao": P("Aprenda a avaliar por múltiplos (EV/EBITDA), a fazer a ponte do valor da empresa para o valor dos sócios e a usar comparáveis com cuidado.",
                           "Learn to value with multiples (EV/EBITDA), to bridge enterprise value to equity value and to use comparables with care.")},
    "abertura": P("Na parede do Gabinete de Valuation há um quadro com preços de empresas parecidas, recortados de relatórios fictícios. A Vera passa o dedo pela coluna dos múltiplos: “O mercado dá uma segunda opinião. Mas cuidado com a ponte: valor da empresa não é valor do sócio”.",
                  "On the Valuation Office wall there's a board with prices of similar companies, cut from fictional reports. Vera runs a finger down the multiples column: “The market gives a second opinion. But watch the bridge: company value isn't owner value”."),
    "licao": {
        "ideia": [P("Um **múltiplo** compara o valor de empresas parecidas com uma medida de resultado. O mais usado em modelos é **EV/EBITDA**: se comparáveis valem 7 vezes o EBITDA, a empresa avaliada vale perto de 7 × o EBITDA dela.",
                    "A **multiple** compares similar companies' value with a measure of results. The most used in models is **EV/EBITDA**: if comparables are worth 7 times EBITDA, the company being valued is worth about 7 × its EBITDA."),
                  P("O EV é de **todos os financiadores**. Para chegar ao valor dos sócios: **equity = EV − dívida líquida** (dívida − caixa). Dividido pelo número de ações, dá o valor por ação.",
                    "EV belongs to **all funders**. To reach owner value: **equity = EV − net debt** (debt − cash). Divided by the number of shares, it gives the value per share.")],
        "termos": [
            termo("Múltiplo", "Multiple", "Valor ÷ uma medida de resultado (EBITDA, lucro, receita) de empresas comparáveis.", "Value ÷ a results measure (EBITDA, profit, revenue) of comparable companies.",
                  "O preço do metro quadrado dos apartamentos vizinhos.", "The price per square metre of neighbouring flats.",
                  "Restaurantes comparáveis a 7 vezes o EBITDA.", "Comparable restaurants at 7 times EBITDA."),
            termo("Ponte EV → equity", "EV-to-equity bridge", "Do valor da empresa ao valor dos sócios: tira a dívida, soma o caixa.", "From company value to owner value: subtract debt, add cash.",
                  "Do preço da casa ao que é seu: preço − financiamento que falta + dinheiro guardado.", "From the house price to what's yours: price − remaining mortgage + savings."),
            termo("Comparáveis", "Comparables", "Empresas parecidas em setor, tamanho, crescimento e risco.", "Companies similar in sector, size, growth and risk."),
        ],
        "exemplo": {
            "contexto": P("Uma empresa tem **EBITDA de R$ 1 milhão**; comparáveis valem **8 vezes** o EBITDA. Ela tem **R$ 3 milhões de dívida** e **R$ 500 mil de caixa**.", "A company has **R$ 1 million EBITDA**; comparables are worth **8 times** EBITDA. It has **R$ 3 million of debt** and **R$ 500k of cash**."),
            "passos": [P("EV = 8 × 1.000.000 = **R$ 8 milhões**.", "EV = 8 × 1,000,000 = **R$ 8 million**."),
                       P("Dívida líquida = 3.000.000 − 500.000 = **R$ 2,5 milhões**.", "Net debt = 3,000,000 − 500,000 = **R$ 2.5 million**."),
                       P("Equity = 8 − 2,5 = **R$ 5,5 milhões**.", "Equity = 8 − 2.5 = **R$ 5.5 million**.")],
            "conclusao": P("Somar a dívida em vez de tirar é o erro mais comum da ponte: daria aos sócios dinheiro que é do banco.", "Adding debt instead of subtracting it is the bridge's most common mistake: it would give owners money that belongs to the bank."),
        },
        "confira": {
            "pergunta": P("EV de R$ 10 milhões, dívida de R$ 3 milhões, caixa de R$ 1 milhão. O equity é…", "EV R$ 10 million, debt R$ 3 million, cash R$ 1 million. Equity is…"),
            "opcoes": [op("R$ 8 milhões", "R$ 8 million", True, "Isso: 10 − (3 − 1).", "Right: 10 − (3 − 1)."),
                       op("R$ 12 milhões", "R$ 12 million", False, "Somou a dívida líquida. Ela sai.", "You added net debt. It comes off."),
                       op("R$ 7 milhões", "R$ 7 million", False, "Faltou devolver o caixa, que é dos sócios.", "Cash, which belongs to owners, needs adding back.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("Uma rede de restaurantes tem **EBITDA de R$ 2 milhões**. Comparáveis valem **7 vezes** o EBITDA. Qual o **EV** pelo múltiplo?", "A restaurant chain has **R$ 2 million EBITDA**. Comparables are worth **7 times** EBITDA. What is **EV** by the multiple?")],
            "resposta": num(EV_M, 1, [(2000000 / 7, 1, "Inverteu: EV = múltiplo × EBITDA.", "Flipped: EV = multiple × EBITDA.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("O múltiplo diz quantas vezes o EBITDA a empresa vale.", "The multiple says how many times EBITDA the company is worth."),
                       P("7 × 2.000.000.", "7 × 2,000,000."),
                       P("Exemplo resolvido: 7 × 2.000.000 = R$ 14.000.000.", "Worked example: 7 × 2,000,000 = R$ 14,000,000.")],
            "regra": P("EV pelo múltiplo = múltiplo dos comparáveis × métrica da empresa. Múltiplo de EV combina com métrica antes dos juros (EBITDA).", "EV by multiple = comparables' multiple × the company's metric. An EV multiple pairs with a pre-interest metric (EBITDA)."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Fiz a ponte da rede: o valor dos sócios ficou maior que o da empresa! Ótima notícia, né?", "I did the chain's bridge: the owners' value came out bigger than the company's! Great news, right?")],
            "previsao": {"pergunta": P("Com dívida maior que o caixa, o equity deve ficar maior ou menor que o EV?", "With debt larger than cash, should equity be bigger or smaller than EV?"),
                         "opcoes": [P("Maior", "Bigger"), P("Menor", "Smaller")], "certa": 1,
                         "explica": P("A dívida líquida é dos bancos. Se ela é positiva, sobra menos para os sócios: equity < EV.", "Net debt belongs to the banks. If it's positive, less is left for owners: equity < EV.")},
            "bancada": {"tipo": "planilha", "titulo": P("Ponte EV → equity da rede (modelo do Tino)", "The chain's EV-to-equity bridge (Tino's model)"),
                        "instrucao": P("Selecione a célula com a fórmula errada e confirme.", "Select the cell with the wrong formula and confirm."),
                        "mostrarFormulas": True,
                        "celulas": [cel("B2", "EV pelo múltiplo", "EV by multiple", 14000000), cel("B3", "Dívida", "Debt", 4000000), cel("B4", "Caixa", "Cash", 1500000),
                                    cel("B5", "Ações", "Shares", 1000000, fmt="int"),
                                    cel("B6", "Dívida líquida", "Net debt", formula="=B3-B4"),
                                    cel("B7", "Equity (valor dos sócios)", "Equity (owners' value)", formula="=B2+B6"),
                                    cel("B8", "Valor por ação", "Value per share", formula="=B7/B5", fmt="num")],
                        "meta": {"tipo": "clicar", "certa": "B7", "fbs": {
                            "B6": P("Dívida menos caixa: está certo.", "Debt minus cash: that's right."),
                            "B8": P("A divisão está certa, mas herda o erro de outra célula.", "The division is right, but it inherits another cell's error.")}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Ligue “Mostrar fórmulas” e leia B7.", "Turn on “Show formulas” and read B7."),
                       P("Equity = EV − dívida líquida.", "Equity = EV − net debt."),
                       P("Exemplo resolvido: B7 soma a dívida líquida. Devia ser =B2−B6.", "Worked example: B7 adds net debt. It should be =B2−B6.")],
            "concluir": P("Com o sinal certo, o equity é R$ 11,5 milhões e o valor por ação, R$ 11,50.", "With the right sign, equity is R$ 11.5 million and value per share R$ 11.50."),
            "regra": P("Equity = EV − dívida líquida. O caixa é dos sócios, a dívida é dos credores.", "Equity = EV − net debt. Cash belongs to owners, debt to lenders."),
        },
        {
            "quem": "fox",
            "pergunta": [P("Então: EV de **R$ 14 milhões**, dívida de **R$ 4 milhões**, caixa de **R$ 1,5 milhão**. Qual o **equity**?", "So: EV **R$ 14 million**, debt **R$ 4 million**, cash **R$ 1.5 million**. What is **equity**?")],
            "resposta": num(EQ_M, 1, [(16500000, 1, "Esse é o número do Tino, com a dívida somada.", "That's Tino's number, with debt added."),
                                      (10000000, 1, "Faltou devolver o caixa: a dívida líquida é 4 − 1,5.", "Cash needs adding back: net debt is 4 − 1.5.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Dívida líquida = 4.000.000 − 1.500.000.", "Net debt = 4,000,000 − 1,500,000."),
                       P("Equity = EV − dívida líquida.", "Equity = EV − net debt."),
                       P("Exemplo resolvido: 14.000.000 − 2.500.000 = R$ 11.500.000.", "Worked example: 14,000,000 − 2,500,000 = R$ 11,500,000.")],
            "regra": P("A ponte EV → equity sempre aparece no modelo, linha a linha, para o comitê ver de onde vem o valor dos sócios.", "The EV-to-equity bridge always appears in the model, line by line, so the committee sees where owner value comes from."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Para a praça no Brasil, o Tino quer usar direto o múltiplo de uma rede americana grande e listada: **12 vezes** o EBITDA. O comitê pergunta: pode?", "For the Brazilian food court, Tino wants to use a large listed US chain's multiple directly: **12 times** EBITDA. The committee asks: can he?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("Só como referência: o comparável difere em tamanho, risco, crescimento, moeda e liquidez; é preciso ajustar e conferir com o DCF", "Only as a reference: the comparable differs in size, risk, growth, currency and liquidity; it must be adjusted and checked against the DCF", True,
               "Isso. Múltiplo é segunda opinião, não verdade. O mercado e o país mudam o preço do risco.", "Right. A multiple is a second opinion, not the truth. The market and country change the price of risk."),
            op("Pode: restaurante é restaurante, e o múltiplo já traz dentro dele o tamanho, o risco e o crescimento de qualquer empresa do setor", "Yes: a restaurant is a restaurant, and the multiple already contains the size, risk and growth of any company in the sector", False, "Um ponto num mercado com outro risco e outro custo de capital não vale o mesmo múltiplo.", "A spot in a market with different risk and cost of capital doesn't get the same multiple."),
            op("Não pode usar múltiplo nunca", "Multiples can never be used", False, "Múltiplos ajudam a checar o DCF, com comparáveis bem escolhidos.", "Multiples help check the DCF, with well-chosen comparables.")]},
        "pistas": [P("O que torna duas empresas comparáveis?", "What makes two companies comparable?"),
                   P("Uma rede grande e listada nos EUA tem o mesmo risco e crescimento de um ponto no Brasil?", "Does a large listed US chain have the same risk and growth as one spot in Brazil?"),
                   P("Exemplo resolvido: use o múltiplo como faixa de referência, ajuste pelas diferenças e compare com o DCF em reais.", "Worked example: use the multiple as a reference range, adjust for the differences and compare with the DCF in reais.")],
        "regra": P("Múltiplos vêm de comparáveis parecidos de verdade; quando não há, servem só de faixa e o DCF lidera.", "Multiples come from truly similar comparables; when there are none, they're only a range and the DCF leads."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Equity = ?", "Equity = ?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("EV − (dívida − caixa)", "EV − (debt − cash)", True, "Isso: a ponte.", "Right: the bridge."),
                     op("EV + dívida", "EV + debt", False, "A dívida é dos credores, sai do valor dos sócios.", "Debt belongs to lenders and comes off owner value.")]}}],
    "diario": P("EV pelo múltiplo = múltiplo dos comparáveis × EBITDA. Equity = EV − dívida líquida (dívida − caixa); por ação, ÷ número de ações. Comparáveis precisam ser parecidos em setor, tamanho, risco, crescimento e mercado; múltiplo é segunda opinião ao DCF.",
                "EV by multiple = comparables' multiple × EBITDA. Equity = EV − net debt (debt − cash); per share, ÷ number of shares. Comparables must be similar in sector, size, risk, growth and market; a multiple is a second opinion to the DCF."),
}

MUNDOS = [
    {"numero": "14", "nome": "Cost of Capital", "tema": P("CAPM, risco país, custo da dívida e WACC", "CAPM, country risk, cost of debt and WACC"),
     "resumo": P("Construir a taxa de desconto em degraus, sem duplicar risco e na mesma moeda e base do fluxo.", "Build the discount rate in steps, without double-counting risk and in the flow's currency and basis."),
     "missoes": ["o-preco-do-risco", "a-taxa-da-empresa"]},
    {"numero": "15", "nome": "Valuation", "tema": P("DCF, valor terminal, múltiplos e ponte EV/equity", "DCF, terminal value, multiples and the EV-to-equity bridge"),
     "resumo": P("Avaliar uma empresa por DCF e por múltiplos, e fazer a ponte até o valor dos sócios.", "Value a company by DCF and by multiples, and bridge to owner value."),
     "missoes": ["o-valor-do-futuro", "multiplos-e-a-ponte"]},
]
MISSOES = [capm, wacc_m, dcf, multiplos]
