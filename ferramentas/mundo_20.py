"""Fox.fin · mundo 20 (Committee): projeto final Meridian Expansion.

Duas missões com rubrica do GDD (compreensão 20, aplicação 30, transferência 30, justificativa 20; domínio com 80%
ou mais e sem erro crítico). Cada etapa declara a dimensão que avalia; as essenciais não podem ser resolvidas só com o
exemplo. Empresas, mercados e números são fictícios. O curso não recomenda investimentos.
"""
from base_missoes import P, op, termo, num, vpl, tir, cats

BR = [-1500000, 420000, 480000, 520000, 540000, 560000]
US = [-300000, 80000, 90000, 95000, 100000, 100000]
TIR_BR = tir(BR) * 100
VPL_BR = vpl(0.15, BR)
VPL_US_BRL = vpl(0.09, US) * 5.00
VPL_BR_ADV = (VPL_BR + 1500000) * 0.8 - 1500000
assert abs(TIR_BR - 19.13) < 0.01 and abs(VPL_BR - 157240.5) < 1 and abs(VPL_US_BRL - 291693.9) < 1 and abs(VPL_BR_ADV + 174207.6) < 1
assert abs(vpl(0.191, BR)) < 3000

RUBRICA = {"minimo": 80, "dimensoes": [
    {"id": "compreensao", "nome": P("Compreensão", "Understanding"), "peso": 20},
    {"id": "aplicacao", "nome": P("Aplicação", "Application"), "peso": 30},
    {"id": "transferencia", "nome": P("Transferência", "Transfer"), "peso": 30},
    {"id": "justificativa", "nome": P("Justificativa", "Justification"), "peso": 20},
]}

PREM = cats(("d", "Premissa com fonte e data", "Assumption with source and date"), ("l", "Lógica do modelo", "Model logic"))

o_modelo = {
    "id": "meridian-expansion-o-modelo", "mundo": "20", "quem": "fox", "rubrica": RUBRICA,
    "titulo": P("Meridian Expansion: o modelo", "Meridian Expansion: the model"),
    "seo": {"slug": "projeto-final-modelagem-financeira",
            "titulo": P("Projeto final de modelagem financeira", "Financial modelling final project"),
            "descricao": P("Projeto final: compare uma concessão de 60 meses no Brasil e nos EUA, com premissas datadas, TIR, VPL em duas moedas e avaliação por rubrica.",
                           "Final project: compare a 60-month concession in Brazil and the US, with dated assumptions, IRR, NPV in two currencies and a rubric assessment.")},
    "abertura": P("O Auditório do Comitê fica no último andar do Instituto Meridian, com janelas para a cidade inteira. Na mesa comprida, uma pasta grossa: “Meridian Expansion”. A Fox ajeita o terno: “Uma concessão de 60 meses para abrir quiosques: uma em São Paulo, outra em Miami. O comitê quer saber qual faz sentido, com que riscos e com que limites. Tudo o que aprendemos vem para esta mesa”.",
                  "The Committee Auditorium is on the Meridian Institute's top floor, with windows over the whole city. On the long table, a thick folder: “Meridian Expansion”. Fox straightens the suit: “A 60-month concession to open kiosks: one in São Paulo, another in Miami. The committee wants to know which one makes sense, with what risks and what limits. Everything we've learned comes to this table”."),
    "licao": {
        "ideia": [P("O projeto final junta tudo: **premissas com fonte e data**, um modelo com **entradas, cálculos e saídas**, **VPL e TIR** na moeda certa, **cenários e risco**, e uma **recomendação** justificada.",
                    "The final project brings it all together: **assumptions with source and date**, a model with **inputs, calculations and outputs**, **NPV and IRR** in the right currency, **scenarios and risk**, and a justified **recommendation**."),
                  P("O comitê avalia com uma **rubrica**: compreensão (20%), aplicação (30%), transferência (30%) e justificativa (20%). Etapa resolvida de primeira vale inteira; com erro ou com a segunda pista, metade; com o exemplo resolvido, nada. Para passar: **80% ou mais**, sem resolver as etapas essenciais só com o exemplo.",
                    "The committee assesses with a **rubric**: understanding (20%), application (30%), transfer (30%) and justification (20%). A step solved first time counts in full; with a mistake or the second hint, half; with the worked example, nothing. To pass: **80% or more**, without solving the essential steps only with the example.")],
        "termos": [
            termo("Concessão", "Concession", "Direito de explorar um espaço ou serviço por um prazo, pagando ao dono.", "The right to operate a space or service for a period, paying the owner.",
                  "Alugar o ponto do quiosque no parque por cinco anos.", "Renting the kiosk spot in the park for five years."),
            termo("Rubrica", "Rubric", "Tabela com os critérios e os pesos da avaliação.", "A table with the assessment's criteria and weights."),
            termo("Data-base", "Base date", "A data em que as premissas (câmbio, impostos, regras) foram consultadas.", "The date on which the assumptions (FX, taxes, rules) were consulted."),
        ],
        "exemplo": {
            "contexto": P("Na concessão de Miami, a Fox espera **30 mil visitantes por mês**, **30%** comprando, com tíquete de **US$ 14**.", "At the Miami concession, Fox expects **30,000 visitors a month**, **30%** buying, with a **US$ 14** ticket."),
            "passos": [P("Pedidos = 30.000 × 30% = 9.000 por mês.", "Orders = 30,000 × 30% = 9,000 a month."),
                       P("Receita = 9.000 × US$ 14 = **US$ 126.000 por mês**.", "Revenue = 9,000 × US$ 14 = **US$ 126,000 a month**."),
                       P("Em dólares, com fonte e data para cada premissa. A conversão para reais vem depois, com o câmbio datado.", "In dollars, with a source and date for each assumption. Conversion to reais comes later, at a dated FX rate.")],
            "conclusao": P("Volume × conversão × preço, na moeda da operação: a receita de qualquer mercado nasce assim.", "Volume × conversion × price, in the operation's currency: any market's revenue starts like this."),
        },
        "confira": {
            "pergunta": P("Para passar no projeto final, é preciso…", "To pass the final project, you need…"),
            "opcoes": [op("80% ou mais na rubrica, sem resolver etapas essenciais só com o exemplo", "80% or more on the rubric, without solving essential steps only with the example", True, "Isso: domínio, não sorte.", "Right: mastery, not luck."),
                       op("Acertar só a última pergunta", "Get just the last question right", False, "A rubrica olha o projeto inteiro.", "The rubric looks at the whole project."),
                       op("Terminar, de qualquer jeito", "Finish, any way at all", False, "Terminar conta para o certificado; a rubrica mostra o domínio.", "Finishing counts for the certificate; the rubric shows mastery.")],
        },
    },
    "etapas": [
        {
            "quem": "fox", "dimensao": "compreensao",
            "pergunta": [P("Antes de qualquer conta, a Fox separa a pasta do Meridian Expansion. O que precisa de **fonte e data** e o que é **lógica do modelo**?", "Before any calculation, Fox sorts the Meridian Expansion folder. What needs a **source and date** and what is **model logic**?")],
            "bancada": {"tipo": "classificar", "titulo": P("A pasta do Meridian Expansion", "The Meridian Expansion folder"), "categorias": PREM, "itens": [
                {"texto": P("**Câmbio** de R$ 5,00 por dólar", "**FX rate** of R$ 5.00 per dollar"), "certa": "d", "fb": P("Câmbio muda todo dia: fonte e data-base.", "FX changes daily: source and base date.")},
                {"texto": P("**Imposto** sobre o lucro nos EUA", "**Tax** on profit in the US"), "certa": "d", "fb": P("Regra de jurisdição: muda com a lei e com o tempo.", "A jurisdiction rule: it changes with law and time.")},
                {"texto": P("**Taxa de 15%** exigida pelo comitê para o Brasil", "The committee's **15% rate** for Brazil"), "certa": "d", "fb": P("Depende dos juros e do risco de hoje: data e método.", "It depends on today's interest and risk: date and method.")},
                {"texto": P("**VPL** = soma dos fluxos descontados − investimento", "**NPV** = sum of discounted flows − investment"), "certa": "l", "fb": P("Matemática: vale em qualquer data.", "Maths: it holds on any date.")},
                {"texto": P("**Checagem**: caixa do balanço = caixa da DFC", "**Check**: balance sheet cash = cash flow cash"), "certa": "l", "fb": P("Estrutura do modelo: vale sempre.", "Model structure: it always holds.")},
            ]},
            "resposta": {"tipo": "meta"},
            "pistas": [P("O que pode estar diferente daqui a um ano?", "What might be different a year from now?"),
                       P("Câmbio, impostos e taxas mudam; fórmulas e checagens não.", "FX, taxes and rates change; formulas and checks don't."),
                       P("Exemplo resolvido: câmbio, imposto e taxa = premissa com fonte e data; VPL e checagem = lógica.", "Worked example: FX, tax and rate = assumption with source and date; NPV and check = logic.")],
            "regra": P("No projeto final, cada premissa de mercado tem fonte e data-base; a lógica fica separada e auditável.", "In the final project, every market assumption has a source and base date; the logic stays separate and auditable."),
        },
        {
            "quem": "tino", "dimensao": "aplicacao", "essencial": True,
            "pergunta": [P("A concessão de São Paulo pede **R$ 1,5 milhão** e gera **R$ 420, 480, 520, 540 e 560 mil** em cinco anos. O comitê exige **15%**. Qual a **TIR**?", "The São Paulo concession needs **R$ 1.5 million** and generates **R$ 420, 480, 520, 540 and 560k** over five years. The committee requires **15%**. What is the **IRR**?")],
            "previsao": {"pergunta": P("A TIR fica…", "The IRR is…"),
                         "opcoes": [P("Abaixo de 15%", "Below 15%"), P("Entre 15% e 25%", "Between 15% and 25%"), P("Acima de 25%", "Above 25%")], "certa": 1,
                         "explica": P("A 15% o VPL é de uns R$ 157 mil, positivo; a TIR passa um pouco de 19%.", "At 15% NPV is about R$ 157k, positive; the IRR is a little over 19%.")},
            "bancada": {"tipo": "fluxo", "fluxos": BR, "taxa": 15, "taxaMax": 30, "passo": 0.1, "periodo": P("ano", "year"),
                        "titulo": P("Concessão de São Paulo, 60 meses", "São Paulo concession, 60 months"),
                        "instrucao": P("Mova a taxa até o VPL ficar perto de zero: essa é a TIR.", "Move the rate until NPV is close to zero: that's the IRR."),
                        "meta": {"tipo": "zero", "tol": 3000}},
            "esperarMeta": True,
            "resposta": num(TIR_BR, 0.15, [(15, 0.05, "15% é a taxa do comitê. A 15% o VPL ainda é positivo: a TIR é maior.", "15% is the committee's rate. At 15% NPV is still positive: the IRR is higher.")], casas=1, unidade=("%", "%")),
            "pistas": [P("Comece em 15% e suba: o VPL vai caindo.", "Start at 15% and go up: NPV keeps falling."),
                       P("O VPL troca de sinal entre 19% e 19,5%.", "NPV changes sign between 19% and 19.5%."),
                       P("Exemplo resolvido: a 19,1% o VPL é de uns R$ 900; a TIR é cerca de 19,1%.", "Worked example: at 19.1% NPV is about R$ 900; the IRR is about 19.1%.")],
            "regra": P("A TIR acima da taxa exigida mostra folga. A folga (aqui, uns 4 pontos) é o que o comitê vai testar com cenários.", "An IRR above the required rate shows slack. The slack (here, about 4 points) is what the committee will test with scenarios."),
        },
        {
            "quem": "vera", "dimensao": "justificativa",
            "pergunta": [P("Com VPL de **R$ 157 mil a 15%** e TIR de **19,1%**, como a Fox deve escrever o resultado de São Paulo no memorando?", "With NPV of **R$ 157k at 15%** and IRR of **19.1%**, how should Fox write São Paulo's result in the memo?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("“Pelas premissas de dez/2026, São Paulo cria valor (VPL de R$ 157 mil a 15%, TIR de 19,1%); a folga de uns 4 pontos ainda precisa passar pelos cenários e pelo estresse.”", "“Under Dec/2026 assumptions, São Paulo creates value (NPV R$ 157k at 15%, IRR 19.1%); the roughly 4-point slack still has to pass scenarios and stress.”", True,
                   "Isso: número, data-base e limite na mesma frase.", "Right: number, base date and limit in the same sentence."),
                op("“São Paulo é um ótimo investimento: invista já.”", "“São Paulo is a great investment: invest now.”", False, "O memorando não dá conselho de investimento; mostra o que o modelo diz e seus limites.", "The memo doesn't give investment advice; it shows what the model says and its limits."),
                op("“A TIR de 19,1% garante 19,1% de retorno.”", "“The 19.1% IRR guarantees a 19.1% return.”", False, "A TIR depende das premissas; nada está garantido.", "IRR depends on the assumptions; nothing is guaranteed.")]},
            "pistas": [P("Uma boa frase de memorando tem número, data-base e limite.", "A good memo sentence has a number, a base date and a limit."),
                       P("Evite promessas e conselhos de investimento.", "Avoid promises and investment advice."),
                       P("Exemplo resolvido: “Pelas premissas de dez/2026, cria valor; a folga ainda precisa passar pelos cenários.”", "Worked example: “Under Dec/2026 assumptions, it creates value; the slack still has to pass scenarios.”")],
            "regra": P("Resultado no memorando: número, data-base, premissa principal e limite. Nunca promessa nem recomendação de investimento.", "Result in the memo: number, base date, main assumption and limit. Never a promise or investment advice."),
        },
    ],
    "transferencia": {
        "quem": "comite", "dimensao": "transferencia",
        "pergunta": [P("Agora Miami: **US$ 300 mil** de investimento e fluxos de **US$ 80, 90, 95, 100 e 100 mil**, a **9% em dólares**. O VPL dá uns **US$ 58.339**. Quanto é esse VPL **em reais**, pelo câmbio de hoje de **R$ 5,00**?",
                       "Now Miami: **US$ 300k** of investment and flows of **US$ 80, 90, 95, 100 and 100k**, at **9% in dollars**. NPV comes to about **US$ 58,339**. What is that NPV **in reais**, at today's rate of **R$ 5.00**?")],
        "dados": {"legenda": P("Concessão de Miami · fluxos em US$, desconto a 9% em dólares (data-base dez/2026)", "Miami concession · flows in US$, discounted at 9% in dollars (base date Dec/2026)"),
                  "colunas": [P("ano", "year"), P("fluxo (US$)", "flow (US$)")],
                  "linhas": [[str(i), f] for i, f in enumerate(US)]},
        "resposta": num(VPL_US_BRL, 50, [(vpl(0.15, US) * 5, 0.3, "Você descontou dólares com a taxa em reais. Use o VPL a 9% e só converta no fim.", "You discounted dollars at the reais rate. Use the 9% NPV and only convert at the end."),
                                          (58338.79, 5, "Esse é o VPL em dólares. Converta pelo câmbio de hoje.", "That's the NPV in dollars. Convert at today's rate.")], casas=0, unidade=("R$", "R$")),
        "pistas": [P("O VPL já está em valor de hoje: converta pelo câmbio de hoje.", "NPV is already in today's value: convert at today's rate."),
                   P("58.339 × 5,00.", "58,339 × 5.00."),
                   P("Exemplo resolvido: ≈ R$ 291.694. Em reais, Miami cria mais valor que São Paulo, mas com outra moeda, outra norma e outros riscos.", "Worked example: ≈ R$ 291,694. In reais, Miami creates more value than São Paulo, but with another currency, standard and risks.")],
        "regra": P("Desconte cada fluxo na própria moeda e converta o VPL pelo câmbio de hoje, com data-base. Só então compare os mercados.", "Discount each flow in its own currency and convert the NPV at today's rate, with a base date. Only then compare the markets."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Para comparar VPLs de dois países, você…", "To compare NPVs from two countries, you…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Desconta cada um na própria moeda e converte o VPL pelo câmbio de hoje", "Discount each in its own currency and convert the NPV at today's rate", True, "Isso.", "Right."),
                     op("Desconta os dois com a mesma taxa, para a comparação dos VPLs ser justa", "Discount both at the same rate, so that the comparison of NPVs is a fair one", False, "Moeda do fluxo e da taxa precisam casar.", "Flow and rate currencies must match.")]}}],
    "diario": P("Projeto final, parte 1: premissas de mercado com fonte e data-base; TIR e VPL de São Paulo em reais; VPL de Miami em dólares a 9%, convertido pelo câmbio de hoje. Memorando: número, data-base, limite, sem promessa.",
                "Final project, part 1: market assumptions with source and base date; São Paulo IRR and NPV in reais; Miami NPV in dollars at 9%, converted at today's rate. Memo: number, base date, limit, no promises."),
}

# ---------------------------------------------------------------------------------------------------
o_comite = {
    "id": "meridian-expansion-o-comite", "mundo": "20", "quem": "vera", "rubrica": RUBRICA,
    "titulo": P("Meridian Expansion: o comitê", "Meridian Expansion: the committee"),
    "seo": {"slug": "como-apresentar-recomendacao-ao-comite",
            "titulo": P("Recomendação financeira ao comitê", "Financial recommendation to the committee"),
            "descricao": P("Aprenda a defender um modelo financeiro diante de um comitê: memorando, objeções sobre premissas, risco e mercado, e uma recomendação com condições.",
                           "Learn to defend a financial model before a committee: memo, objections on assumptions, risk and market, and a recommendation with conditions.")},
    "abertura": P("As portas do Auditório se abrem. O Comitê, um cervo de óculos e voz calma, pede silêncio. A Vera sussurra para você e para a Fox: “Eles vão fazer três objeções: premissas, risco e mercado. Responder bem não é ter todas as respostas; é mostrar o que o modelo sabe, o que não sabe e o que fazer com isso”.",
                  "The Auditorium doors open. The Committee, a bespectacled deer with a calm voice, asks for silence. Vera whispers to you and Fox: “They'll raise three objections: assumptions, risk and market. Answering well isn't having every answer; it's showing what the model knows, what it doesn't and what to do about it”."),
    "licao": {
        "ideia": [P("Um **memorando de investimento** começa pela **recomendação** e pela pergunta de decisão; depois vêm os números principais, as premissas que mais pesam, os riscos e os **limites** do modelo.",
                    "An **investment memo** starts with the **recommendation** and the decision question; then come the main numbers, the heaviest assumptions, the risks and the model's **limits**."),
                  P("A recomendação pode ser **aprovar**, **aprovar com condições** ou **não aprovar**, desde que bem justificada. Condições boas são verificáveis: um marco, um limite, um teste. E o curso não faz recomendação de investimento real: o comitê é fictício, o método é que é de verdade.",
                    "The recommendation can be to **approve**, **approve with conditions** or **decline**, as long as it's well justified. Good conditions are verifiable: a milestone, a limit, a test. And the course doesn't make real investment recommendations: the committee is fictional; the method is real.")],
        "termos": [
            termo("Memorando de investimento", "Investment memo", "Documento curto que leva a decisão ao comitê: recomendação, números, riscos e limites.", "A short document that brings the decision to the committee: recommendation, numbers, risks and limits."),
            termo("Aprovação com condições", "Conditional approval", "Sim, desde que marcos ou limites verificáveis sejam cumpridos.", "Yes, provided verifiable milestones or limits are met.",
                  "Pode ir à festa se voltar até meia-noite e mandar mensagem ao chegar.", "You can go to the party if you're back by midnight and text when you arrive."),
            termo("Covenant", "Covenant", "Limite que o banco põe no contrato, como dívida líquida até 3× o EBITDA.", "A limit the bank puts in the contract, such as net debt up to 3× EBITDA."),
        ],
        "exemplo": {
            "contexto": P("O memorando do Meridian Expansion começa assim:", "The Meridian Expansion memo starts like this:"),
            "passos": [P("**Recomendação**: aprovar São Paulo com condições; Miami em estudo.", "**Recommendation**: approve São Paulo with conditions; Miami under study."),
                       P("**Números**: VPL, TIR, cenários e estresse, com data-base.", "**Numbers**: NPV, IRR, scenarios and stress, with base date."),
                       P("**Riscos e limites**: o que pode dar errado, o que o modelo não sabe e o que medir nos primeiros meses.", "**Risks and limits**: what can go wrong, what the model doesn't know and what to measure in the first months.")],
            "conclusao": P("O comitê lê a primeira linha e decide se lê o resto: comece pela recomendação.", "The committee reads the first line and decides whether to read the rest: start with the recommendation."),
        },
        "confira": {
            "pergunta": P("Qual destas é uma condição verificável?", "Which of these is a verifiable condition?"),
            "opcoes": [op("Abrir o segundo quiosque só se o primeiro vender 9 mil pedidos por mês por três meses", "Open the second kiosk only if the first sells 9,000 orders a month for three months", True, "Isso: dá para medir e decidir.", "Right: it can be measured and decided."),
                       op("Seguir com os dois quiosques e torcer para a demanda ir bem nos primeiros três meses", "Go ahead with both kiosks and hope demand goes well over the first three months", False, "Torcer não é condição.", "Hoping isn't a condition."),
                       op("Ficar atento ao mercado", "Keep an eye on the market", False, "Vago demais para alguém conferir.", "Too vague for anyone to check.")],
        },
    },
    "etapas": [
        {
            "quem": "vera", "dimensao": "compreensao",
            "pergunta": [P("Qual a **ordem** certa do memorando do Meridian Expansion?", "What is the right **order** for the Meridian Expansion memo?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Recomendação e pergunta de decisão → números principais → premissas que mais pesam → riscos e limites", "Recommendation and decision question → main numbers → heaviest assumptions → risks and limits", True,
                   "Isso: o comitê sabe logo o que se pede e por quê.", "Right: the committee knows straight away what is asked and why."),
                op("Todas as abas da planilha, na ordem em que foram feitas, para o comitê acompanhar cada conta até o resultado", "Every spreadsheet tab, in the order they were made, so the committee can follow each sum to the result", False, "O memorando resume; a planilha vai como anexo.", "The memo summarises; the spreadsheet goes as an appendix."),
                op("Riscos primeiro, recomendação no fim, como suspense", "Risks first, recommendation at the end, as suspense", False, "Suspense é bom em filme, não em comitê.", "Suspense is good in films, not in committees.")]},
            "pistas": [P("O que o comitê precisa saber na primeira linha?", "What does the committee need to know in the first line?"),
                       P("Depois da recomendação, o que a sustenta e o que a ameaça.", "After the recommendation, what supports it and what threatens it."),
                       P("Exemplo resolvido: recomendação → números → premissas → riscos e limites.", "Worked example: recommendation → numbers → assumptions → risks and limits.")],
            "regra": P("Memorando: comece pela recomendação. Números, premissas, riscos e limites vêm para sustentá-la.", "Memo: start with the recommendation. Numbers, assumptions, risks and limits come to support it."),
        },
        {
            "quem": "comite", "dimensao": "aplicacao",
            "pergunta": [P("Objeção de risco: “E se a receita cair?”. No estresse, o EBITDA do grupo vai a **R$ 337,5 mil** e a dívida líquida é de **R$ 900 mil**. O covenant do banco é **até 3,0×**. Quanto dá a **dívida líquida ÷ EBITDA**?", "Risk objection: “What if revenue falls?”. Under stress, group EBITDA goes to **R$ 337.5k** and net debt is **R$ 900k**. The bank covenant is **up to 3.0×**. What is **net debt ÷ EBITDA**?")],
            "resposta": num(900000 / 337500, 0.02, [(337500 / 900000, 0.02, "Inverteu: dívida em cima, EBITDA embaixo.", "Flipped: debt on top, EBITDA below.")], casas=2, unidade=("×", "×")),
            "pistas": [P("Alavancagem = dívida líquida ÷ EBITDA.", "Leverage = net debt ÷ EBITDA."),
                       P("900.000 ÷ 337.500.", "900,000 ÷ 337,500."),
                       P("Exemplo resolvido: ≈ 2,67×, abaixo do limite de 3,0×, mas com pouca folga.", "Worked example: ≈ 2.67×, below the 3.0× limit, but with little slack.")],
            "regra": P("Resposta à objeção de risco: o número do estresse, o limite do contrato e a folga entre os dois.", "Answer to the risk objection: the stress number, the contract limit and the slack between them."),
        },
        {
            "quem": "comite", "dimensao": "justificativa", "essencial": True,
            "pergunta": [P("Última pergunta do comitê: “Qual é a recomendação?”. São Paulo: VPL de R$ 157 mil, TIR de 19,1%, mas perde R$ 174 mil se os fluxos caírem 20%. Miami: VPL de R$ 292 mil em reais, com câmbio, norma e mercado novos para o instituto.",
                           "The committee's last question: “What is the recommendation?”. São Paulo: NPV R$ 157k, IRR 19.1%, but loses R$ 174k if flows fall 20%. Miami: NPV R$ 292k in reais, with FX, standards and a market new to the institute.")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Aprovar São Paulo com condições (segundo quiosque só com a demanda comprovada, alavancagem abaixo de 3,0×) e levar Miami a um estudo com dados locais e câmbio datado antes de decidir", "Approve São Paulo with conditions (second kiosk only with proven demand, leverage below 3.0×) and take Miami to a study with local data and a dated FX rate before deciding", True,
                   "Isso. Recomendação clara, condições verificáveis e limites ditos com franqueza.", "Right. A clear recommendation, verifiable conditions and limits stated frankly."),
                op("Aprovar Miami, porque tem o maior VPL", "Approve Miami, because it has the highest NPV", False, "O maior VPL vem com riscos que o modelo ainda não mediu bem: moeda, norma e mercado novos.", "The highest NPV comes with risks the model hasn't measured well yet: new currency, standards and market."),
                op("Recomendar que os sócios comprem ações de redes de café", "Recommend the partners buy coffee-chain shares", False, "Isso foge da pergunta e é conselho de investimento, que o memorando não dá.", "That dodges the question and is investment advice, which the memo doesn't give."),
                op("Não recomendar nada: o futuro é incerto", "Recommend nothing: the future is uncertain", False, "O comitê precisa de uma decisão justificada; a incerteza entra como condição e limite.", "The committee needs a justified decision; uncertainty goes in as conditions and limits.")]},
            "pistas": [P("Qual projeto o instituto entende melhor? Qual tem mais incerteza?", "Which project does the institute understand better? Which has more uncertainty?"),
                       P("Uma boa recomendação tem decisão, condições verificáveis e próximos passos.", "A good recommendation has a decision, verifiable conditions and next steps."),
                       P("Exemplo resolvido: aprovar São Paulo com condições e estudar Miami com dados locais antes de decidir.", "Worked example: approve São Paulo with conditions and study Miami with local data before deciding.")],
            "regra": P("A recomendação final é uma decisão com condições e limites, apoiada no modelo. Nunca uma promessa, nunca um conselho de investimento.", "The final recommendation is a decision with conditions and limits, backed by the model. Never a promise, never investment advice."),
        },
    ],
    "transferencia": {
        "quem": "comite", "dimensao": "transferencia",
        "pergunta": [P("Objeção de premissa: “E se os fluxos de São Paulo forem **20% menores** em todos os anos?”. O valor presente dos fluxos a 15% é de **R$ 1.657.241**. Qual o **VPL** nesse caso?", "Assumption objection: “What if São Paulo's flows are **20% lower** every year?”. The present value of flows at 15% is **R$ 1,657,241**. What is **NPV** in that case?")],
        "resposta": num(VPL_BR_ADV, 300, [(VPL_BR * 0.8, 1, "O investimento não cai 20%: só os fluxos.", "The investment doesn't fall 20%: only the flows."),
                                          (1657241 * 0.8, 0.3, "Faltou tirar o investimento de R$ 1,5 milhão.", "The R$ 1.5 million investment still needs subtracting.")], casas=0, unidade=("R$", "R$")),
        "pistas": [P("Fluxos 20% menores = valor presente × 0,8.", "Flows 20% lower = present value × 0.8."),
                   P("VPL = 1.657.241 × 0,8 − 1.500.000.", "NPV = 1,657,241 × 0.8 − 1,500,000."),
                   P("Exemplo resolvido: 1.325.793 − 1.500.000 ≈ −R$ 174.208. Por isso a aprovação vem com condições.", "Worked example: 1,325,793 − 1,500,000 ≈ −R$ 174,208. That's why approval comes with conditions.")],
        "regra": P("Responda à objeção com o número: quanto o VPL muda e qual condição protege a decisão.", "Answer the objection with the number: how much NPV changes and which condition protects the decision."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Uma boa recomendação ao comitê tem…", "A good committee recommendation has…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Decisão, condições verificáveis e limites", "A decision, verifiable conditions and limits", True, "Isso.", "Right."),
                     op("Uma promessa de retorno, para os sócios ficarem tranquilos", "A promise of return, so that the partners feel at ease", False, "Nada de promessa.", "No promises.")]}}],
    "diario": P("Projeto final, parte 2: memorando começa pela recomendação; objeções de premissa, risco e mercado se respondem com números, limites e folgas. Recomendação = decisão + condições verificáveis + limites, sem promessa e sem conselho de investimento.",
                "Final project, part 2: the memo starts with the recommendation; objections on assumptions, risk and market are answered with numbers, limits and slack. Recommendation = decision + verifiable conditions + limits, no promises and no investment advice."),
}

MUNDOS = [
    {"numero": "20", "nome": "Committee", "tema": P("Projeto final Meridian Expansion", "Meridian Expansion final project"),
     "resumo": P("Modelar uma concessão no Brasil e nos EUA e defender a recomendação diante do comitê, com rubrica.", "Model a concession in Brazil and the US and defend the recommendation before the committee, with a rubric."),
     "missoes": ["meridian-expansion-o-modelo", "meridian-expansion-o-comite"]},
]
MISSOES = [o_modelo, o_comite]
