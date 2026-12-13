#!/usr/bin/env python3
"""Fox.fin · conteúdo das missões do MVP (lote 1: mundos 01 a 04).

Fonte única do conteúdo do jogo: este arquivo gera conteudo/mundos.json e conteudo/missoes/<id>.json.
    python3 ferramentas/gerar_missoes.py            # grava os arquivos
    python3 ferramentas/gerar_missoes.py --conferir # só confere se os arquivos estão em dia (usado no CI)

Formato de uma etapa (lido por js/jogo/motor.js):
    pergunta   fala da personagem (pode ter **destaque**)
    dados      documento-fonte mostrado junto (tabela, opcional)
    previsao   { pergunta, opcoes, certa, explica }: escolher e dizer a certeza ANTES de ver a bancada
    bancada    { tipo, ... } uma das bancadas de js/jogo/bancadas.js (planilha, juros, fluxo, taxas, classificar, tabela)
    resposta   { tipo: 'meta' } (vale a meta da bancada) | { tipo: 'escolha', opcoes } | { tipo: 'numero', valor, tol, erros }
    esperarMeta  com bancada de meta e resposta de escolha ou número: a pergunta só aparece depois da meta
    pistas     degraus; o último é sempre um exemplo resolvido
    concluir   texto depois do acerto;  regra: frase para o caderno do analista
Os números são de empresas fictícias, para ensinar (não são dados reais nem recomendação de investimento).
As contas conferidas aqui (assert) usam as mesmas fórmulas da js/jogo/logica.js.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEST = RAIZ / "conteudo"


def P(pt, en):
    return {"pt": pt, "en": en}


def op(pt, en, ok=False, fb_pt="", fb_en=""):
    o = {"texto": P(pt, en), "ok": ok}
    if fb_pt:
        o["fb"] = P(fb_pt, fb_en)
    return o


def termo(t_pt, t_en, d_pt, d_en, dia_pt="", dia_en="", res_pt="", res_en=""):
    tm = {"termo": P(t_pt, t_en), "def": P(d_pt, d_en)}
    if dia_pt:
        tm["dia"] = P(dia_pt, dia_en)
    if res_pt:
        tm["reserva"] = P(res_pt, res_en)  # chave antiga: "no Instituto Meridian"
    return tm


def cel(ref, pt, en, valor=None, formula=None, fmt="moeda", entrada=None, check=False, un=None):
    c = {"ref": ref, "rotulo": P(pt, en), "fmt": fmt}
    if formula:
        c["formula"] = formula
    else:
        c["valor"] = valor
        c["entrada"] = True if entrada is None else entrada
    if check:
        c["check"] = True
    if un:
        c["unidade"] = P(*un)
    return c


def num(valor, tol, erros=(), casas=2, unidade=None, pergunta=None):
    r = {"tipo": "numero", "valor": round(valor, 6), "tol": tol, "casas": casas,
         "erros": [{"valor": round(v, 6), "tol": t, "fb": P(a, b)} for v, t, a, b in erros]}
    if unidade:
        r["unidade"] = P(*unidade)
    if pergunta:
        r["pergunta"] = P(*pergunta)
    return r


def vpl(taxa, fluxos):
    return sum(c / (1 + taxa) ** t for t, c in enumerate(fluxos))


def tir(fluxos):
    lo, hi = -0.99, 10.0
    for _ in range(300):
        m = (lo + hi) / 2
        if vpl(m, fluxos) > 0:
            lo = m
        else:
            hi = m
    return lo


ENTR = {"id": "e", "texto": P("Entrada (premissa)", "Input (assumption)")}
CALC = {"id": "c", "texto": P("Cálculo (fórmula)", "Calculation (formula)")}
SAID = {"id": "s", "texto": P("Saída (responde à pergunta)", "Output (answers the question)")}

# ===================================================================================================
# MUNDO 01 · FOUNDATIONS
# ===================================================================================================
# Café Lume: preço 6, 200 cafés/dia, 26 dias, custo variável 2, fixo 12.000
LUCRO_LUME = 6 * 200 * 26 - (2 * 200 * 26 + 12000)
assert LUCRO_LUME == 8800
assert 4 * 150 * 26 - 12000 == 3600            # previsão: com 150 cafés o lucro cai 59%, mais que os 25% dos cafés
assert 0 <= 4 * 116 * 26 - 12000 <= 500 and 4 * 115 * 26 - 12000 < 0

pergunta = {
    "id": "a-pergunta-do-modelo", "mundo": "01", "quem": "fox",
    "titulo": P("A pergunta do modelo", "The model's question"),
    "seo": {"slug": "o-que-e-modelo-financeiro",
            "titulo": P("O que é modelo financeiro: aula grátis", "What a financial model is: free lesson"),
            "descricao": P("Aprenda do zero o que é um modelo financeiro: premissas, cálculos e saídas, horizonte e unidade, numa planilha interativa de uma cafeteria fictícia.",
                           "Learn from scratch what a financial model is: assumptions, calculations and outputs, horizon and unit, in a fictional coffee shop's interactive sheet.")},
    "abertura": P("Primeiro dia no Instituto Meridian. Na sua mesa, um pedido do Café Lume: “Vale a pena abrir aos domingos?”. Fox, a raposa analista que vai acompanhar você, sorri: “Toda planilha boa começa assim, com uma pergunta”.",
                  "First day at the Meridian Institute. On your desk, a request from Café Lume: “Is it worth opening on Sundays?”. Fox, the analyst fox who will be with you, smiles: “Every good spreadsheet starts like this, with a question”."),
    "licao": {
        "ideia": [P("Um **modelo financeiro** é uma planilha feita para responder a uma pergunta de decisão: abrir ou não, investir ou não, quanto cobrar.",
                    "A **financial model** is a spreadsheet built to answer a decision question: open or not, invest or not, how much to charge."),
                  P("Ele tem três partes. As **entradas** são as premissas, números que você escolhe ou pesquisa. Os **cálculos** são fórmulas que só usam as entradas. A **saída** é o resultado que responde à pergunta.",
                    "It has three parts. The **inputs** are the assumptions, numbers you choose or research. The **calculations** are formulas that only use the inputs. The **output** is the result that answers the question.")],
        "termos": [
            termo("Entrada (premissa)", "Input (assumption)", "Um número que você escolhe, pesquisa ou recebe: preço, quantidade, taxa. Muda de cenário para cenário.",
                  "A number you choose, research or receive: price, quantity, rate. It changes from scenario to scenario.",
                  "O preço do pão na padaria da esquina.", "The price of bread at the corner bakery.",
                  "O Café Lume cobra R$ 6 por café.", "Café Lume charges R$ 6 per coffee."),
            termo("Cálculo", "Calculation", "Uma fórmula que junta entradas. Ninguém digita o resultado: a planilha calcula.",
                  "A formula that combines inputs. Nobody types the result: the spreadsheet calculates it.",
                  "Total da compra = preço × quantidade.", "Purchase total = price × quantity.",
                  "Receita do mês = preço × cafés por dia × dias abertos.", "Monthly revenue = price × coffees per day × days open."),
            termo("Saída", "Output", "O número que responde à pergunta de decisão.", "The number that answers the decision question.",
                  "“Sobra dinheiro no fim do mês?”", "“Is there money left at the end of the month?”",
                  "O lucro de um domingo responde se vale abrir aos domingos.", "The profit of one Sunday answers whether it's worth opening on Sundays."),
            termo("Horizonte", "Horizon", "Por quanto tempo o modelo olha para a frente, e em que passo (mês, ano).",
                  "How far ahead the model looks, and in what step (month, year).",
                  "Planejar as férias do ano que vem, mês a mês.", "Planning next year's holiday, month by month.",
                  "Um contrato de aluguel de 5 anos pede 60 meses de projeção.", "A 5-year lease calls for 60 months of projection."),
        ],
        "exemplo": {
            "contexto": P("O Café Lume quer saber se dá lucro abrir aos domingos. Num domingo: **café a R$ 6**, **150 cafés**, **custo de R$ 2 por café** e **R$ 400** de funcionário extra.",
                          "Café Lume wants to know if opening on Sundays is profitable. On a Sunday: **coffee at R$ 6**, **150 coffees**, **R$ 2 cost per coffee** and **R$ 400** for an extra employee."),
            "passos": [P("**Entradas:** R$ 6, 150 cafés, R$ 2 e R$ 400. São premissas: alguém pesquisou ou estimou.", "**Inputs:** R$ 6, 150 coffees, R$ 2 and R$ 400. They are assumptions: someone researched or estimated them."),
                       P("**Cálculo:** receita = 6 × 150 = R$ 900; custos = 2 × 150 + 400 = R$ 700.", "**Calculation:** revenue = 6 × 150 = R$ 900; costs = 2 × 150 + 400 = R$ 700."),
                       P("**Saída:** lucro do domingo = 900 − 700 = **R$ 200**. Responde à pergunta: sim, se as premissas valerem.", "**Output:** Sunday profit = 900 − 700 = **R$ 200**. It answers the question: yes, if the assumptions hold.")],
            "conclusao": P("A saída só é tão boa quanto as entradas. Se vierem 100 cafés em vez de 150, o lucro vira prejuízo. Por isso as premissas ficam à vista, separadas.",
                           "The output is only as good as the inputs. If 100 coffees come instead of 150, profit turns into a loss. That's why the assumptions stay in plain sight, kept apart."),
        },
        "confira": {
            "pergunta": P("Você digitou **12%** numa célula chamada “taxa de juros do empréstimo”. Essa célula é…", "You typed **12%** in a cell called “loan interest rate”. That cell is…"),
            "opcoes": [op("Uma entrada (premissa)", "An input (assumption)", True, "Isso: foi digitada e pode mudar de cenário para cenário.", "Right: it was typed in and can change from scenario to scenario."),
                       op("Um cálculo", "A calculation", False, "Cálculo é fórmula. Aqui alguém digitou o número.", "A calculation is a formula. Here someone typed the number."),
                       op("A saída do modelo", "The model's output", False, "A saída responde à pergunta de decisão. A taxa é um ingrediente.", "The output answers the decision question. The rate is an ingredient.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Vamos arrumar a planilha do Café Lume. Diga o papel de cada célula.", "Let's tidy up Café Lume's spreadsheet. Say the role of each cell.")],
            "bancada": {"tipo": "classificar", "titulo": P("Planilha do Café Lume", "Café Lume's spreadsheet"), "categorias": [ENTR, CALC, SAID], "itens": [
                {"texto": P("**Preço do café:** R$ 6,00 (digitado)", "**Coffee price:** R$ 6.00 (typed in)"), "certa": "e",
                 "fb": P("Foi digitado e pode mudar: é premissa.", "It was typed in and can change: it's an assumption.")},
                {"texto": P("**Receita do mês** = preço × cafés por dia × dias", "**Monthly revenue** = price × coffees per day × days"), "certa": "c",
                 "fb": P("É uma fórmula que junta entradas.", "It's a formula combining inputs.")},
                {"texto": P("**Lucro do domingo**, o número que diz se vale abrir", "**Sunday profit**, the number that says whether to open"), "certa": "s",
                 "fb": P("É o número que responde à pergunta: a saída.", "It's the number that answers the question: the output.")},
            ]},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Pergunte para cada célula: alguém digitou, a planilha calculou ou é a resposta da pergunta?", "Ask of each cell: did someone type it, did the spreadsheet calculate it, or is it the answer to the question?"),
                       P("Só uma das três é a resposta para “vale abrir aos domingos?”.", "Only one of the three is the answer to “is it worth opening on Sundays?”."),
                       P("Exemplo resolvido: preço digitado = entrada; receita = fórmula = cálculo; lucro do domingo = saída.", "Worked example: typed price = input; revenue = formula = calculation; Sunday profit = output.")],
            "regra": P("Entradas, cálculos e saídas ficam separados: quem lê a planilha vê na hora o que é premissa e o que é resultado.", "Inputs, calculations and outputs stay apart: whoever reads the spreadsheet sees at once what's an assumption and what's a result."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Oi, sou o Tino, analista novo também. Já fechei: o modelo diz que o Café Lume lucra **R$ 8.800 por mês**. Então está garantido, né?",
                           "Hi, I'm Tino, a new analyst too. I'm done: the model says Café Lume makes **R$ 8,800 a month**. So it's guaranteed, right?")],
            "previsao": {"pergunta": P("Se os cafés por dia caírem de 200 para 150 (25% a menos), o lucro do mês cai…", "If coffees per day drop from 200 to 150 (25% fewer), monthly profit falls…"),
                         "opcoes": [P("Uns 25%, igual aos cafés", "About 25%, same as the coffees"), P("Mais de 25%", "More than 25%"), P("Menos de 25%", "Less than 25%")], "certa": 1,
                         "explica": P("O lucro cai de R$ 8.800 para R$ 3.600, quase 60%. O custo fixo de R$ 12.000 não diminui quando vendem menos, então o lucro sente mais que as vendas.",
                                      "Profit drops from R$ 8,800 to R$ 3,600, almost 60%. The R$ 12,000 fixed cost doesn't shrink when sales fall, so profit feels it more than sales do.")},
            "bancada": {"tipo": "planilha", "titulo": P("Modelo do mês do Café Lume", "Café Lume's monthly model"),
                        "instrucao": P("Mude **só os cafés por dia** até o lucro do mês ficar entre R$ 0 e R$ 500: é o mínimo para não ter prejuízo.", "Change **only the coffees per day** until monthly profit is between R$ 0 and R$ 500: that's the minimum to avoid a loss."),
                        "celulas": [cel("B2", "Preço do café", "Coffee price", 6), cel("B3", "Cafés por dia", "Coffees per day", 200, fmt="int"),
                                    cel("B4", "Dias abertos no mês", "Days open per month", 26, fmt="int"), cel("B5", "Custo variável por café", "Variable cost per coffee", 2),
                                    cel("B6", "Custo fixo do mês", "Monthly fixed cost", 12000),
                                    cel("B7", "Receita do mês", "Monthly revenue", formula="=B2*B3*B4"), cel("B8", "Custos do mês", "Monthly costs", formula="=B5*B3*B4+B6"),
                                    cel("B9", "Lucro do mês", "Monthly profit", formula="=B7-B8")],
                        "editaveis": ["B3"], "saida": "B9",
                        "meta": {"tipo": "alvo", "celula": "B9", "min": 0, "max": 500}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Com cerca de 116 cafés por dia o lucro zera. O que isso diz sobre o “está garantido” do Tino?", "At about 116 coffees a day profit hits zero. What does that say about Tino's “it's guaranteed”?"), "opcoes": [
                op("O resultado só vale se as premissas valerem: falta dizer de onde vêm os 200 cafés por dia", "The result only holds if the assumptions hold: we still need to say where the 200 coffees a day come from", True,
                   "Isso. O modelo não garante nada: ele mostra o que acontece SE as premissas forem verdade.", "Right. The model guarantees nothing: it shows what happens IF the assumptions are true."),
                op("O modelo está errado e deve ir para o lixo", "The model is wrong and should be thrown away", False, "As contas estão certas. O que falta é justificar as premissas e mostrar a margem de segurança.", "The maths is right. What's missing is justifying the assumptions and showing the safety margin."),
                op("É só pôr mais cafés por dia na planilha para lucrar mais", "Just put more coffees per day in the spreadsheet to earn more", False, "Mudar a planilha não muda o mundo: os clientes precisam aparecer de verdade.", "Changing the spreadsheet doesn't change the world: the customers have to actually show up.")]},
            "pistas": [P("Cada café a mais traz R$ 6 e custa R$ 2: sobram R$ 4. Por mês, são 26 dias.", "Each extra coffee brings R$ 6 and costs R$ 2: R$ 4 left over. Per month, that's 26 days."),
                       P("O lucro zera quando 4 × cafés × 26 = 12.000 de custo fixo.", "Profit hits zero when 4 × coffees × 26 = 12,000 of fixed cost."),
                       P("Exemplo resolvido: 12.000 ÷ (4 × 26) ≈ 115,4. Com 116 cafés por dia o lucro fica em R$ 64. Abaixo disso, prejuízo.", "Worked example: 12,000 ÷ (4 × 26) ≈ 115.4. At 116 coffees a day profit is R$ 64. Below that, a loss.")],
            "regra": P("Um modelo mostra o que acontece SE as premissas valerem. Mexa nas entradas para ver quanta folga o resultado tem.", "A model shows what happens IF the assumptions hold. Move the inputs to see how much slack the result has."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Sou a Vera, mentora de campo. O Café Lume pensa numa **segunda loja**, num ponto com **contrato de aluguel de 5 anos**. Que horizonte o modelo precisa ter?",
                           "I'm Vera, field mentor. Café Lume is considering a **second shop**, in a spot with a **5-year lease**. What horizon does the model need?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Um mês, como o modelo de agora", "One month, like the current model", False, "Um mês não mostra o aluguel dos outros 59 nem a reforma que se paga aos poucos.", "One month doesn't show the rent for the other 59 or the refit that pays back slowly."),
                op("12 meses, porque orçamento é anual", "12 months, because budgets are annual", False, "O compromisso dura 5 anos: depois do primeiro ano o aluguel continua.", "The commitment lasts 5 years: after the first year the rent continues."),
                op("60 meses, mês a mês, cobrindo o contrato inteiro", "60 months, month by month, covering the whole lease", True, "Isso: o horizonte acompanha a decisão. O passo mensal mostra a sazonalidade e o caixa.", "Right: the horizon follows the decision. The monthly step shows seasonality and cash."),
                op("30 anos, para garantir", "30 years, just in case", False, "Ir muito além do contrato mistura premissas que ninguém consegue justificar.", "Going far beyond the lease mixes in assumptions nobody can justify.")]},
            "pistas": [P("Quanto tempo dura o compromisso que a decisão cria?", "How long does the commitment created by the decision last?"),
                       P("5 anos são quantos meses?", "How many months are 5 years?"),
                       P("Exemplo resolvido: contrato de 5 anos → horizonte de 60 meses, em passo mensal.", "Worked example: 5-year lease → 60-month horizon, in monthly steps.")],
            "regra": P("O horizonte acompanha a decisão: dure o que durar o compromisso, no passo que mostre o que importa (em geral, mês a mês).", "The horizon follows the decision: as long as the commitment lasts, in a step that shows what matters (usually month by month)."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso novo do comitê: a **Oficina Pedal** quer saber se vale contratar mais um mecânico. Classifique as células da planilha deles.",
                       "New committee case: **Oficina Pedal** wants to know if hiring another mechanic is worth it. Classify the cells in their spreadsheet.")],
        "bancada": {"tipo": "classificar", "titulo": P("Planilha da Oficina Pedal", "Oficina Pedal's spreadsheet"), "categorias": [ENTR, CALC, SAID], "itens": [
            {"texto": P("**Preço médio do conserto:** R$ 80", "**Average repair price:** R$ 80"), "certa": "e", "fb": P("Número digitado, premissa do negócio.", "Typed number, a business assumption.")},
            {"texto": P("**Consertos por semana com o novo mecânico:** 55", "**Repairs per week with the new mechanic:** 55"), "certa": "e", "fb": P("É uma estimativa: entrada, mesmo sendo sobre o futuro.", "It's an estimate: an input, even though it's about the future.")},
            {"texto": P("**Receita semanal** = preço × consertos", "**Weekly revenue** = price × repairs"), "certa": "c", "fb": P("Fórmula que junta entradas.", "A formula combining inputs.")},
            {"texto": P("**Checagem:** soma dos meses − total do ano", "**Check:** sum of months − year total"), "certa": "c", "fb": P("É uma fórmula que confere outras: cálculo.", "It's a formula that checks others: a calculation.")},
            {"texto": P("**Lucro a mais por mês com o mecânico novo**", "**Extra monthly profit with the new mechanic**"), "certa": "s", "fb": P("Responde à pergunta “vale contratar?”.", "It answers “is hiring worth it?”.")},
        ]},
        "resposta": {"tipo": "meta"},
        "pistas": [P("Estimativas sobre o futuro também são entradas.", "Estimates about the future are inputs too."),
                   P("Uma checagem é uma fórmula. Qual célula responde “vale contratar?”?", "A check is a formula. Which cell answers “is hiring worth it?”?"),
                   P("Exemplo resolvido: preço e consertos estimados = entradas; receita e checagem = cálculos; lucro a mais = saída.", "Worked example: price and estimated repairs = inputs; revenue and check = calculations; extra profit = output.")],
        "regra": P("Estimativa é premissa, não resultado: fica nas entradas, à vista, com a fonte.", "An estimate is an assumption, not a result: it lives with the inputs, in plain sight, with its source."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Numa planilha, a célula “receita” mostra R$ 31.200, mas não tem fórmula: alguém digitou o número. Qual o problema?", "In a spreadsheet, the “revenue” cell shows R$ 31,200 but has no formula: someone typed the number. What's the problem?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Nenhum, o número está certo", "None, the number is right", False, "Está certo hoje. Quando o preço mudar, ela não acompanha.", "It's right today. When the price changes, it won't follow."),
                     op("Se uma entrada mudar, a receita não se atualiza: devia ser um cálculo", "If an input changes, revenue won't update: it should be a calculation", True, "Isso: resultado digitado à mão quebra a ligação entre premissas e saída.", "Right: a hand-typed result breaks the link between assumptions and output.")]}}],
    "diario": P("Um modelo responde a uma pergunta de decisão. Entradas (premissas) ficam separadas e à vista; cálculos usam só fórmulas; a saída responde à pergunta, num horizonte que acompanha a decisão. O resultado vale SE as premissas valerem.",
                "A model answers a decision question. Inputs (assumptions) stay apart and visible; calculations use formulas only; the output answers the question, over a horizon that follows the decision. The result holds IF the assumptions hold."),
}

# ---------------------------------------------------------------------------------------------------
assert 420 - 300000 == -299580
assert 2000 * 26 - 40000 == 12000
unidades = {
    "id": "unidades-que-nao-se-misturam", "mundo": "01", "quem": "fox",
    "titulo": P("Unidades que não se misturam", "Units that don't mix"),
    "seo": {"slug": "unidades-e-periodos-em-modelos-financeiros",
            "titulo": P("Unidades e períodos em planilhas: aula grátis", "Units and periods in financial models: free lesson"),
            "descricao": P("Aprenda a não misturar reais com mil reais, valores por dia, mês e ano, e saldo com fluxo: os erros mais comuns em planilhas financeiras.",
                           "Learn not to mix units with thousands, per-day, per-month and per-year values, and balances with flows: the most common spreadsheet mistakes.")},
    "abertura": P("O Tino passou a manhã num modelo e chegou animado com um resultado estranho: o café que vende bem daria um prejuízo enorme. A Fox pega a caneta: “Antes de olhar as contas, olhe as unidades”.",
                  "Tino spent the morning on a model and came back excited about an odd result: the coffee shop that sells well would make a huge loss. Fox picks up a pen: “Before looking at the maths, look at the units”."),
    "licao": {
        "ideia": [P("Todo número de um modelo tem **unidade** (R$, R$ mil, %, cafés) e, quando é um movimento, **período** (por dia, por mês, por ano).",
                    "Every number in a model has a **unit** (R$, R$ thousand, %, coffees) and, when it's a movement, a **period** (per day, per month, per year)."),
                  P("Misturar unidades gera erros de mil vezes; misturar períodos, de 12 ou 30 vezes. A regra é simples: escreva a unidade no rótulo e converta **antes** de somar.",
                    "Mixing units creates thousand-fold errors; mixing periods, 12- or 30-fold ones. The rule is simple: write the unit in the label and convert **before** adding up.")],
        "termos": [
            termo("Unidade", "Unit", "Em que o número está medido: reais, mil reais, porcentagem, unidades vendidas.", "What the number is measured in: reais, thousands of reais, percent, units sold.",
                  "Um bolo pede 0,5 kg ou 500 g de farinha: o mesmo, em unidades diferentes.", "A cake needs 0.5 kg or 500 g of flour: the same, in different units.",
                  "Receita de R$ 420 mil pode estar escrita como 420 (R$ mil) ou 420.000 (R$).", "Revenue of R$ 420k can be written as 420 (R$ thousand) or 420,000 (R$)."),
            termo("Período", "Period", "O intervalo de tempo de um movimento: por dia, por mês, por ano.", "The time span of a movement: per day, per month, per year.",
                  "Salário é por mês; conta de luz também.", "Salary is per month; so is the electricity bill.",
                  "Aluguel de R$ 4.500 por mês são R$ 54.000 por ano.", "Rent of R$ 4,500 a month is R$ 54,000 a year."),
            termo("Saldo e fluxo", "Balance and flow", "**Saldo** é uma foto numa data (o caixa em 31/12). **Fluxo** é um filme de um período (a receita de dezembro).",
                  "A **balance** is a snapshot on a date (cash on 31 Dec). A **flow** is a film of a period (December's revenue).",
                  "Quanto tem na conta hoje (saldo) e quanto entrou no mês (fluxo).", "How much is in the account today (balance) and how much came in this month (flow).",
                  "Caixa do Café Lume em 31/12 é saldo; vendas de dezembro são fluxo.", "Café Lume's cash on 31 Dec is a balance; December sales are a flow."),
        ],
        "exemplo": {
            "contexto": P("O contador mandou: **receita anual de 360 (R$ mil)** e **aluguel de R$ 4.000 por mês**. Quanto sobra no ano depois do aluguel?",
                          "The accountant sent: **annual revenue of 360 (R$ thousand)** and **rent of R$ 4,000 a month**. How much is left in the year after rent?"),
            "passos": [P("Mesma unidade: 360 mil reais = **R$ 360.000**.", "Same unit: 360 thousand reais = **R$ 360,000**."),
                       P("Mesmo período: R$ 4.000 por mês × 12 = **R$ 48.000 por ano**.", "Same period: R$ 4,000 a month × 12 = **R$ 48,000 a year**."),
                       P("Agora sim: 360.000 − 48.000 = **R$ 312.000 por ano**.", "Now we can: 360,000 − 48,000 = **R$ 312,000 a year**.")],
            "conclusao": P("Sem converter, a conta 360 − 4.000 daria −3.640: um absurdo que só aparece porque as unidades não batiam.", "Without converting, 360 − 4,000 would give −3,640: nonsense that only shows up because the units didn't match."),
        },
        "confira": {
            "pergunta": P("A receita é de **R$ 30 mil por mês**. Qual a receita do ano?", "Revenue is **R$ 30k a month**. What is the annual revenue?"),
            "opcoes": [op("R$ 30 mil", "R$ 30k", False, "Isso é um mês. O ano tem 12.", "That's one month. The year has 12."),
                       op("R$ 360 mil", "R$ 360k", True, "Isso: 30 × 12 = 360.", "Right: 30 × 12 = 360."),
                       op("R$ 2,5 mil", "R$ 2.5k", False, "Você dividiu por 12. Para ir de mês para ano, multiplica.", "You divided by 12. To go from month to year, multiply.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Para aquecer: o aluguel do Café Lume é **R$ 4.500 por mês**. Quanto isso dá **por ano**?", "Warm-up: Café Lume's rent is **R$ 4,500 a month**. How much is that **per year**?")],
            "resposta": num(54000, 0.5, [(4500, 0.5, "Esse é o valor de um mês. Um ano tem 12 meses.", "That's one month's amount. A year has 12 months."),
                                         (375, 0.5, "Você dividiu por 12. De mês para ano, multiplica.", "You divided by 12. From month to year, multiply.")], casas=0, unidade=("R$ por ano", "R$ per year")),
            "pistas": [P("Quantos meses tem um ano?", "How many months are in a year?"),
                       P("Multiplique o valor mensal por 12.", "Multiply the monthly amount by 12."),
                       P("Exemplo resolvido: 4.500 × 12 = 54.000 reais por ano.", "Worked example: 4,500 × 12 = 54,000 reais a year.")],
            "regra": P("De mês para ano, × 12; de ano para mês, ÷ 12. Escreva o período no rótulo.", "From month to year, × 12; from year to month, ÷ 12. Write the period in the label."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Olha que estranho: o café vende bem, mas meu modelo deu **prejuízo de R$ 299.580** no ano!", "Look how weird: the coffee shop sells well, but my model shows a **loss of R$ 299,580** for the year!")],
            "previsao": {"pergunta": P("Onde você acha que está o problema?", "Where do you think the problem is?"),
                         "opcoes": [P("Na fórmula do lucro", "In the profit formula"), P("Numa entrada com unidade diferente das outras", "In an input with a different unit from the others"), P("Os custos estão altos mesmo", "Costs really are high")], "certa": 1,
                         "explica": P("A fórmula receita − custos está certa. O problema é que a receita foi digitada em mil reais e os custos em reais.", "The revenue − costs formula is right. The problem is that revenue was typed in thousands of reais and costs in reais.")},
            "bancada": {"tipo": "planilha", "titulo": P("Modelo anual do Tino", "Tino's annual model"),
                        "instrucao": P("Selecione a célula que causa o erro e confirme.", "Select the cell causing the error and confirm."),
                        "celulas": [cel("B2", "Receita anual", "Annual revenue", 420, fmt="num", un=("R$ mil", "R$ thousand")),
                                    cel("B3", "Custos anuais", "Annual costs", 300000), cel("B4", "Lucro anual", "Annual profit", formula="=B2-B3")],
                        "meta": {"tipo": "clicar", "certa": "B2", "fbs": {
                            "B3": P("Os custos estão em reais, como o resto do modelo. Olhe a unidade de cada rótulo.", "Costs are in reais, like the rest of the model. Check each label's unit."),
                            "B4": P("A fórmula B2 − B3 está certa. O erro vem de uma das entradas.", "The B2 − B3 formula is right. The error comes from one of the inputs.")}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Leia a unidade escrita ao lado de cada número.", "Read the unit written next to each number."),
                       P("420 o quê? 300.000 o quê?", "420 what? 300,000 what?"),
                       P("Exemplo resolvido: B2 está em mil reais (420 = R$ 420.000) e B3 em reais. A conta certa é 420.000 − 300.000 = R$ 120.000 de lucro.", "Worked example: B2 is in thousands of reais (420 = R$ 420,000) and B3 in reais. The right calculation is 420,000 − 300,000 = R$ 120,000 profit.")],
            "concluir": P("Com a receita em reais, o lucro anual é R$ 120.000, não um prejuízo.", "With revenue in reais, annual profit is R$ 120,000, not a loss."),
            "regra": P("Resultado absurdo? Antes de mexer nas fórmulas, confira as unidades das entradas.", "Absurd result? Before touching the formulas, check the inputs' units."),
        },
        {
            "quem": "vera",
            "pergunta": [P("O café fatura **R$ 2.000 por dia** e abre **26 dias por mês**. Os custos fixos são **R$ 40.000 por mês**. Quanto sobra **por mês** antes dos custos variáveis?",
                           "The coffee shop takes **R$ 2,000 a day** and opens **26 days a month**. Fixed costs are **R$ 40,000 a month**. How much is left **per month** before variable costs?")],
            "resposta": num(12000, 0.5, [(-38000, 0.5, "Você subtraiu um valor mensal de um diário. Leve a receita para o mês primeiro.", "You subtracted a monthly amount from a daily one. Bring revenue to the month first."),
                                         (20000, 0.5, "O café abre 26 dias, não 30.", "The shop opens 26 days, not 30.")], casas=0, unidade=("R$ por mês", "R$ per month")),
            "pistas": [P("Os dois números precisam estar no mesmo período.", "Both numbers need to be in the same period."),
                       P("Receita do mês = 2.000 × 26.", "Monthly revenue = 2,000 × 26."),
                       P("Exemplo resolvido: 2.000 × 26 = 52.000 por mês; 52.000 − 40.000 = R$ 12.000.", "Worked example: 2,000 × 26 = 52,000 a month; 52,000 − 40,000 = R$ 12,000.")],
            "regra": P("Converta para o mesmo período, com os dias de verdade do negócio, antes de somar ou subtrair.", "Convert to the same period, using the business's real days, before adding or subtracting."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso novo: o comitê recebeu números soltos de uma empresa de entregas. Para cada um, diga se é **saldo** (foto numa data) ou **fluxo** (movimento de um período).",
                       "New case: the committee received loose numbers from a delivery company. For each, say whether it's a **balance** (snapshot on a date) or a **flow** (movement over a period).")],
        "bancada": {"tipo": "classificar", "titulo": P("Números da empresa de entregas", "The delivery company's numbers"),
                    "categorias": [{"id": "sal", "texto": P("Saldo (numa data)", "Balance (on a date)")}, {"id": "flu", "texto": P("Fluxo (num período)", "Flow (over a period)")}], "itens": [
            {"texto": P("**Caixa em 31/12:** R$ 80 mil", "**Cash on 31 Dec:** R$ 80k"), "certa": "sal", "fb": P("Uma data só: é foto, saldo.", "A single date: a snapshot, a balance.")},
            {"texto": P("**Receita de dezembro:** R$ 50 mil", "**December revenue:** R$ 50k"), "certa": "flu", "fb": P("Acumula ao longo do mês: fluxo.", "It builds up over the month: a flow.")},
            {"texto": P("**Dívida com o banco em 30/06:** R$ 120 mil", "**Bank debt on 30 Jun:** R$ 120k"), "certa": "sal", "fb": P("Quanto se deve naquela data: saldo.", "What's owed on that date: a balance.")},
            {"texto": P("**Juros pagos no ano:** R$ 14 mil", "**Interest paid during the year:** R$ 14k"), "certa": "flu", "fb": P("Movimento de um período: fluxo.", "Movement over a period: a flow.")},
            {"texto": P("**Motos na garagem no fim do mês:** 12", "**Motorbikes in the garage at month end:** 12"), "certa": "sal", "fb": P("Contagem numa data: saldo (não precisa ser dinheiro).", "A count on a date: a balance (it needn't be money).")},
        ]},
        "resposta": {"tipo": "meta"},
        "pistas": [P("Tem uma data só (“em 31/12”) ou um período (“no ano”, “de dezembro”)?", "Is there a single date (“on 31 Dec”) or a period (“during the year”, “in December”)?"),
                   P("Saldo responde “quanto tem?”; fluxo responde “quanto passou?”.", "A balance answers “how much is there?”; a flow answers “how much went through?”."),
                   P("Exemplo resolvido: caixa, dívida e motos numa data = saldos; receita e juros de um período = fluxos.", "Worked example: cash, debt and motorbikes on a date = balances; revenue and interest over a period = flows.")],
        "regra": P("Saldo é foto numa data; fluxo é filme de um período. Não se somam como se fossem a mesma coisa.", "A balance is a snapshot on a date; a flow is a film of a period. They don't add up as if they were the same thing."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Um custo é de R$ 1.500 por **semana**. Para somar com custos **mensais**, o que fazer?", "A cost is R$ 1,500 per **week**. To add it to **monthly** costs, what do you do?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Somar direto, R$ 1.500", "Add it directly, R$ 1,500", False, "Semana e mês são períodos diferentes.", "Week and month are different periods."),
                     op("Converter para o mês (cerca de 1.500 × 52 ÷ 12 ≈ R$ 6.500) e depois somar", "Convert to the month (about 1,500 × 52 ÷ 12 ≈ R$ 6,500) and then add", True, "Isso: o ano tem 52 semanas, então o mês tem cerca de 4,33.", "Right: a year has 52 weeks, so a month has about 4.33.")]}}],
    "diario": P("Todo número tem unidade e, se for movimento, período. Escreva os dois no rótulo e converta antes de somar: R$ mil com R$ mil, mês com mês. Saldo é foto numa data; fluxo é filme de um período.",
                "Every number has a unit and, if it's a movement, a period. Write both in the label and convert before adding: R$ thousand with R$ thousand, month with month. A balance is a snapshot on a date; a flow is a film of a period."),
}

# ===================================================================================================
# MUNDO 02 · SHEETS
# ===================================================================================================
assert 2000 * 0.05 * 25 * 30 == 75000 and 2000 * 0.05 * 30 * 30 == 90000
planilha = {
    "id": "a-planilha-que-se-explica", "mundo": "02", "quem": "fox",
    "titulo": P("A planilha que se explica", "The spreadsheet that explains itself"),
    "seo": {"slug": "formulas-e-referencias-em-planilhas",
            "titulo": P("Fórmulas e referências em planilhas: aula grátis", "Formulas and cell references: free lesson"),
            "descricao": P("Aprenda a montar uma planilha financeira auditável: referências de célula, fórmulas sem números escondidos e cores para entradas e cálculos.",
                           "Learn to build an auditable financial spreadsheet: cell references, formulas with no hidden numbers and colours for inputs and calculations.")},
    "abertura": P("A Praça Aurora, operadora de praças de alimentação, mandou a planilha de um quiosque. Ela funciona, mas ninguém do comitê consegue dizer de onde vem cada número. A Fox suspira: “Uma planilha precisa se explicar sozinha”.",
                  "Praça Aurora, a food court operator, sent the spreadsheet for a kiosk. It works, but nobody on the committee can tell where each number comes from. Fox sighs: “A spreadsheet has to explain itself”."),
    "licao": {
        "ideia": [P("Numa planilha auditável, toda conta usa **referências de célula** (=B2*B3), e as premissas ficam em células próprias. Mude uma entrada e tudo o que depende dela se atualiza.",
                    "In an auditable spreadsheet, every calculation uses **cell references** (=B2*B3), and assumptions live in their own cells. Change an input and everything that depends on it updates."),
                  P("O pecado clássico é digitar um número **dentro** da fórmula (=B2*0,08). Funciona hoje, mas a premissa fica escondida e não muda quando o cenário muda. Por convenção, **entradas em azul**, **fórmulas em preto**.",
                    "The classic sin is typing a number **inside** the formula (=B2*0.08). It works today, but the assumption is hidden and won't change when the scenario does. By convention, **inputs in blue**, **formulas in black**.")],
        "termos": [
            termo("Referência de célula", "Cell reference", "O endereço de uma célula, como B2 (coluna B, linha 2). A fórmula lê o valor que estiver lá.", "A cell's address, such as B2 (column B, row 2). The formula reads whatever value is there.",
                  "Como dizer “a gaveta 2 do armário B” em vez de descrever o que tem dentro.", "Like saying “drawer 2 of cabinet B” instead of describing what's inside.",
                  "=B2*B3 multiplica o preço (B2) pela quantidade (B3).", "=B2*B3 multiplies the price (B2) by the quantity (B3)."),
            termo("Fórmula", "Formula", "Uma conta que começa com = e usa referências. O resultado se refaz sozinho quando as entradas mudam.", "A calculation starting with = that uses references. The result redoes itself when the inputs change.",
                  "A calculadora do mercado que soma de novo se você troca um item.", "A supermarket till that adds up again when you swap an item.",
                  "Receita do mês = clientes × tíquete médio.", "Monthly revenue = customers × average ticket."),
            termo("Número fixo na fórmula", "Hard-coded number", "Um valor digitado dentro de uma fórmula (=B2*0,08). Esconde uma premissa e quebra quando o cenário muda.", "A value typed inside a formula (=B2*0.08). It hides an assumption and breaks when the scenario changes.",
                  "Uma receita de bolo que diz “uma xícara do de sempre”: só quem escreveu sabe.", "A cake recipe that says “one cup of the usual”: only the author knows.",
                  "O imposto calculado com 8% escondido, enquanto a premissa diz 6%.", "Tax calculated with a hidden 8%, while the assumption says 6%."),
            termo("Cores de convenção", "Colour convention", "Entradas em azul, fórmulas em preto: quem abre a planilha sabe na hora onde pode mexer.", "Inputs in blue, formulas in black: whoever opens the spreadsheet knows at once where they can change things.",
                  "Placas de trânsito: a cor já diz o tipo de aviso.", "Road signs: the colour already tells you the kind of warning.",
                  "Nas planilhas do Instituto Meridian, só as células azuis aceitam digitação.", "In Meridian Institute spreadsheets, only blue cells accept typing."),
        ],
        "exemplo": {
            "contexto": P("Quiosque da Praça Aurora: **preço R$ 6** em B2, **200 vendas** em B3. A receita em B4 é **=B2*B3**. Mude o preço para 7 e veja o que acontece.",
                          "Praça Aurora kiosk: **price R$ 6** in B2, **200 sales** in B3. Revenue in B4 is **=B2*B3**. Change the price to 7 and see what happens."),
            "bancada": {"tipo": "planilha", "titulo": P("Teste de referência", "Reference test"),
                        "celulas": [cel("B2", "Preço", "Price", 6), cel("B3", "Vendas", "Sales", 200, fmt="int"), cel("B4", "Receita", "Revenue", formula="=B2*B3")],
                        "mostrarFormulas": True},
            "passos": [P("B4 não guarda 1.200: guarda a **conta** =B2*B3.", "B4 doesn't store 1,200: it stores the **calculation** =B2*B3."),
                       P("Com preço 7, a receita vira **R$ 1.400** sozinha.", "With price 7, revenue becomes **R$ 1,400** on its own."),
                       P("Se B4 fosse =6*200, continuaria 1.200, errado e sem aviso.", "If B4 were =6*200, it would stay at 1,200, wrong and silent.")],
            "conclusao": P("Referência mantém a planilha viva. Número digitado na fórmula a congela.", "References keep the spreadsheet alive. A number typed into the formula freezes it."),
        },
        "confira": {
            "pergunta": P("A célula do imposto está **=B4*0,06**. Qual o risco?", "The tax cell is **=B4*0.06**. What's the risk?"),
            "opcoes": [op("Nenhum, 6% é a alíquota certa", "None, 6% is the right rate", False, "Hoje. Quando a alíquota mudar, ninguém vai achar o 6% escondido.", "Today. When the rate changes, nobody will find the hidden 6%."),
                       op("A alíquota fica escondida: se mudar, a fórmula não acompanha", "The rate is hidden: if it changes, the formula won't follow", True, "Isso: o certo é pôr 6% numa célula de entrada e referenciar.", "Right: the proper way is to put 6% in an input cell and reference it."),
                       op("A planilha fica mais lenta", "The spreadsheet gets slower", False, "Não é questão de velocidade, e sim de premissa escondida.", "It isn't about speed, it's about a hidden assumption.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("O comitê quer saber: **que tíquete médio** leva a receita do quiosque a **R$ 90.000** por mês? A planilha responde, se você mexer na entrada certa.",
                           "The committee wants to know: **what average ticket** takes the kiosk's revenue to **R$ 90,000** a month? The spreadsheet answers, if you change the right input.")],
            "previsao": {"pergunta": P("Para a receita subir de R$ 75.000 para R$ 90.000 (20% a mais), o tíquete precisa subir…", "For revenue to rise from R$ 75,000 to R$ 90,000 (20% more), the ticket needs to rise…"),
                         "opcoes": [P("Exatamente 20%", "Exactly 20%"), P("Mais que 20%", "More than 20%"), P("Menos que 20%", "Less than 20%")], "certa": 0,
                         "explica": P("A receita é uma multiplicação: se só o tíquete muda, 20% a mais nele dá 20% a mais na receita (R$ 25 → R$ 30).", "Revenue is a multiplication: if only the ticket changes, 20% more on it gives 20% more revenue (R$ 25 → R$ 30).")},
            "bancada": {"tipo": "planilha", "titulo": P("Quiosque da Praça Aurora", "Praça Aurora kiosk"),
                        "instrucao": P("Mude o **tíquete médio** até a receita do mês chegar a R$ 90.000.", "Change the **average ticket** until monthly revenue reaches R$ 90,000."),
                        "celulas": [cel("B2", "Visitantes por dia", "Visitors per day", 2000, fmt="int"), cel("B3", "Conversão (compram)", "Conversion (buy)", 0.05, fmt="pct"),
                                    cel("B4", "Tíquete médio", "Average ticket", 25), cel("B5", "Dias no mês", "Days in the month", 30, fmt="int"),
                                    cel("B6", "Clientes no mês", "Customers per month", formula="=B2*B3*B5", fmt="int"), cel("B7", "Receita do mês", "Monthly revenue", formula="=B6*B4")],
                        "editaveis": ["B4"], "saida": "B7", "mostrarFormulas": True,
                        "meta": {"tipo": "alvo", "celula": "B7", "min": 89999.5, "max": 90000.5}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Clientes no mês ficam iguais: 2.000 × 5% × 30 = 3.000.", "Customers per month stay the same: 2,000 × 5% × 30 = 3,000."),
                       P("Receita = 3.000 × tíquete. Que tíquete dá 90.000?", "Revenue = 3,000 × ticket. Which ticket gives 90,000?"),
                       P("Exemplo resolvido: 90.000 ÷ 3.000 = R$ 30 de tíquete médio.", "Worked example: 90,000 ÷ 3,000 = R$ 30 average ticket.")],
            "regra": P("Mexa só nas entradas (azuis) e deixe as fórmulas trabalharem: a planilha responde “e se?” na hora.", "Change only the inputs (blue) and let the formulas work: the spreadsheet answers “what if?” instantly."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Agora a parte de impostos. A premissa diz **6%**, mas o imposto deu **R$ 6.000** sobre R$ 75.000, o que é 8%. Alguma célula esconde um número. Qual?",
                           "Now the tax part. The assumption says **6%**, but tax came to **R$ 6,000** on R$ 75,000, which is 8%. Some cell is hiding a number. Which one?")],
            "bancada": {"tipo": "planilha", "titulo": P("Impostos do quiosque", "Kiosk taxes"),
                        "instrucao": P("Selecione uma célula para ver a fórmula dela na barra de cima. Quando achar a culpada, confirme.", "Select a cell to see its formula in the bar above. When you find the culprit, confirm."),
                        "celulas": [cel("B2", "Receita do mês", "Monthly revenue", 75000), cel("B3", "Alíquota do imposto", "Tax rate", 0.06, fmt="pct"),
                                    cel("B4", "Imposto do mês", "Monthly tax", formula="=B2*0.08"), cel("B5", "Receita líquida", "Net revenue", formula="=B2-B4")],
                        "meta": {"tipo": "clicar", "certa": "B4", "fbs": {
                            "B2": P("É uma entrada digitada, em azul: está no lugar certo.", "It's a typed input, in blue: it's in the right place."),
                            "B3": P("É a premissa de 6%, em azul. O problema é que alguém não está usando ela.", "It's the 6% assumption, in blue. The problem is someone isn't using it."),
                            "B5": P("=B2-B4 só usa referências. Está certa; o erro vem de antes.", "=B2-B4 only uses references. It's right; the error comes from earlier.")}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Olhe as fórmulas: alguma tem um número digitado no meio?", "Look at the formulas: does any have a number typed in the middle?"),
                       P("Ligue “Mostrar fórmulas” e procure algo que não seja uma referência.", "Turn on “Show formulas” and look for something that isn't a reference."),
                       P("Exemplo resolvido: B4 é =B2*0,08. O 8% está escondido na fórmula e ignora a premissa de 6% em B3.", "Worked example: B4 is =B2*0.08. The 8% is hidden in the formula and ignores the 6% assumption in B3.")],
            "regra": P("Número digitado dentro de fórmula é premissa escondida. Toda premissa mora numa célula de entrada.", "A number typed inside a formula is a hidden assumption. Every assumption lives in an input cell."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Achei! Vou consertar o B4. Qual destas fórmulas eu ponho?", "Found it! I'll fix B4. Which of these formulas should I put in?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("=B2*6%", "=B2*6%", False, "Continua com a alíquota escondida, só que agora certa. Na próxima mudança, o erro volta.", "The rate is still hidden, just correct now. At the next change, the error comes back."),
                op("=B2*B3", "=B2*B3", True, "Isso: receita × alíquota, as duas por referência. Se a alíquota mudar em B3, o imposto acompanha.", "Right: revenue × rate, both by reference. If the rate changes in B3, the tax follows."),
                op("=75000*B3", "=75000*B3", False, "Agora a receita ficou escondida. Quando o mês mudar, o imposto não acompanha.", "Now revenue is hidden. When the month changes, tax won't follow."),
                op("=4500", "=4500", False, "Resultado digitado: não acompanha nada.", "A typed result: it follows nothing.")]},
            "pistas": [P("A fórmula certa não tem nenhum número digitado.", "The right formula has no typed numbers."),
                       P("Quais células guardam a receita e a alíquota?", "Which cells hold revenue and the rate?"),
                       P("Exemplo resolvido: imposto = receita (B2) × alíquota (B3) → =B2*B3 = R$ 4.500.", "Worked example: tax = revenue (B2) × rate (B3) → =B2*B3 = R$ 4,500.")],
            "concluir": P("Com =B2*B3, o imposto fica em R$ 4.500 e a receita líquida em R$ 70.500.", "With =B2*B3, tax is R$ 4,500 and net revenue R$ 70,500."),
            "regra": P("Fórmula boa só tem referências (e operações). Nenhum número de negócio digitado dentro.", "A good formula has only references (and operations). No business number typed inside."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso novo: a planilha de uma **escola de idiomas** projeta dois anos. Uma célula esconde uma premissa de negócio. Qual?",
                       "New case: a **language school**'s spreadsheet projects two years. One cell hides a business assumption. Which?")],
        "bancada": {"tipo": "planilha", "titulo": P("Escola de idiomas", "Language school"),
                    "instrucao": P("Selecione a célula que esconde uma premissa e confirme.", "Select the cell that hides an assumption and confirm."),
                    "celulas": [cel("B2", "Mensalidade", "Monthly fee", 400), cel("B3", "Alunos", "Students", 120, fmt="int"),
                                cel("B4", "Receita do mês", "Monthly revenue", formula="=B2*B3"), cel("B5", "Receita do ano 1", "Year 1 revenue", formula="=B4*12"),
                                cel("B6", "Receita do ano 2", "Year 2 revenue", formula="=B5*1.1")],
                    "mostrarFormulas": True,
                    "meta": {"tipo": "clicar", "certa": "B6", "fbs": {
                        "B5": P("12 meses por ano é uma constante, não uma premissa: não muda de cenário para cenário. Há quem prefira uma célula “meses por ano”, mas não é aqui que mora o risco.",
                                "12 months a year is a constant, not an assumption: it doesn't change between scenarios. Some prefer a “months per year” cell, but that's not where the risk lies."),
                        "B4": P("=B2*B3 só usa referências.", "=B2*B3 only uses references."),
                        "B2": P("Entrada em azul: está no lugar certo.", "An input in blue: it's in the right place."),
                        "B3": P("Entrada em azul: está no lugar certo.", "An input in blue: it's in the right place.")}}},
        "resposta": {"tipo": "meta"},
        "pistas": [P("Uma constante (que nunca muda) é diferente de uma premissa (que muda de cenário para cenário).", "A constant (that never changes) is different from an assumption (that changes between scenarios)."),
                   P("Qual número digitado é uma aposta sobre o futuro?", "Which typed number is a bet about the future?"),
                   P("Exemplo resolvido: B6 = B5 × 1,1 esconde um crescimento de 10% no ano 2. Isso é premissa: devia estar numa célula “crescimento”.", "Worked example: B6 = B5 × 1.1 hides 10% growth in year 2. That's an assumption: it should be in a “growth” cell.")],
        "regra": P("Constante (12 meses no ano) pode aparecer; premissa (crescimento, preço, taxa) nunca fica escondida em fórmula.", "A constant (12 months a year) may appear; an assumption (growth, price, rate) is never hidden in a formula."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Por que as entradas ficam em azul e as fórmulas em preto?", "Why are inputs blue and formulas black?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Para quem abre a planilha saber na hora onde pode mexer e o que é calculado", "So whoever opens the spreadsheet knows at once where they can change things and what's calculated", True, "Isso: a cor separa premissa de cálculo.", "Right: colour separates assumption from calculation."),
                     op("Só por estética", "Just for looks", False, "É uma convenção de auditoria: evita digitar por cima de fórmulas.", "It's an auditing convention: it stops people typing over formulas.")]}}],
    "diario": P("Planilha auditável: premissas em células de entrada (azuis), fórmulas só com referências (pretas). Nada de número de negócio digitado dentro de fórmula: é premissa escondida. Mude uma entrada e tudo se atualiza.",
                "Auditable spreadsheet: assumptions in input cells (blue), formulas with references only (black). No business number typed inside a formula: that's a hidden assumption. Change an input and everything updates."),
}

# ---------------------------------------------------------------------------------------------------
assert 30000 + 32000 + 3400 + 36000 - 132000 == -30600
assert 20000 + 45000 - 16000 - 39500 == 9500 and 4000 + 9500 + 12000 == 25500
checagens = {
    "id": "checagens-que-avisam", "mundo": "02", "quem": "fox",
    "titulo": P("Checagens que avisam", "Checks that warn you"),
    "seo": {"slug": "checagens-em-planilhas-financeiras",
            "titulo": P("Checagens em planilhas financeiras: aula grátis", "Checks in financial spreadsheets: free lesson"),
            "descricao": P("Aprenda a criar checagens que acendem quando algo não fecha: partes contra o total, caixa contra o extrato e erros de sinal, numa planilha interativa.",
                           "Learn to build checks that light up when something doesn't add up: parts against the total, cash against the bank statement and sign errors.")},
    "abertura": P("Uma planilha com 60 meses e centenas de fórmulas tem erros, sempre. A Vera não pergunta “tem erro?”, pergunta “como você ficaria sabendo?”. Hoje você aprende a fazer a planilha avisar sozinha.",
                  "A spreadsheet with 60 months and hundreds of formulas has errors, always. Vera doesn't ask “is there an error?”, she asks “how would you find out?”. Today you learn to make the spreadsheet warn you on its own."),
    "licao": {
        "ideia": [P("Uma **checagem** é uma célula que calcula uma diferença que **deveria dar zero**: soma das partes − total, saldo calculado − saldo do extrato, ativo − passivo − patrimônio.",
                    "A **check** is a cell that calculates a difference that **should be zero**: sum of parts − total, calculated balance − statement balance, assets − liabilities − equity."),
                  P("Zero: tudo fecha. Diferente de zero: tem erro em algum lugar, e a checagem já diz o tamanho dele. Um erro de **sinal** (custo positivo onde devia ser negativo) aparece em dobro.",
                    "Zero: it all adds up. Not zero: there's an error somewhere, and the check already tells you its size. A **sign** error (a positive cost where it should be negative) shows up doubled.")],
        "termos": [
            termo("Checagem", "Check", "Fórmula que deve dar zero quando o modelo está consistente. Acende um alerta se não der.", "A formula that should be zero when the model is consistent. It raises an alert if it isn't.",
                  "Conferir o troco: o que você deu − o que custou − o troco = 0.", "Checking your change: what you gave − what it cost − the change = 0.",
                  "Soma dos trimestres − total do ano = 0.", "Sum of quarters − year total = 0."),
            termo("Conciliação", "Reconciliation", "Comparar o número da planilha com um documento externo (extrato, nota, relatório) e explicar a diferença.", "Comparing the spreadsheet's number with an outside document (statement, invoice, report) and explaining the difference.",
                  "Bater o extrato do banco com o que você anotou de gastos.", "Matching your bank statement with the spending you noted down.",
                  "O saldo calculado do Café Lume bate com o extrato?", "Does Café Lume's calculated balance match the statement?"),
            termo("Convenção de sinal", "Sign convention", "Uma regra única para entradas e saídas de dinheiro (por exemplo: receitas positivas, custos negativos) seguida na planilha inteira.", "A single rule for money in and out (for example: revenue positive, costs negative) followed across the whole spreadsheet.",
                  "No extrato, débito aparece com sinal de menos.", "On a statement, debits show with a minus sign.",
                  "Um custo de R$ 4.000 lançado como +4.000 deixa o lucro R$ 8.000 alto demais.", "A R$ 4,000 cost entered as +4,000 makes profit R$ 8,000 too high."),
        ],
        "exemplo": {
            "contexto": P("Receita mensal de um quiosque: **jan 10.000, fev 12.000, mar 11.000**. O contador informa **33.000** no trimestre.", "A kiosk's monthly revenue: **Jan 10,000, Feb 12,000, Mar 11,000**. The accountant reports **33,000** for the quarter."),
            "passos": [P("Soma das partes: 10.000 + 12.000 + 11.000 = **33.000**.", "Sum of parts: 10,000 + 12,000 + 11,000 = **33,000**."),
                       P("Checagem: soma − total = 33.000 − 33.000 = **0** ✓.", "Check: sum − total = 33,000 − 33,000 = **0** ✓."),
                       P("Se março tivesse sido digitado 1.100, a checagem daria **−9.900**: o tamanho exato do erro.", "If March had been typed as 1,100, the check would show **−9,900**: the exact size of the error.")],
            "conclusao": P("A checagem não diz onde está o erro, mas diz que ele existe e quanto vale. Isso já encurta a busca.", "The check doesn't say where the error is, but it says it exists and how big it is. That already shortens the search."),
        },
        "confira": {
            "pergunta": P("A checagem “soma dos meses − total do ano” deu **900**. O que isso quer dizer?", "The “sum of months − year total” check came out as **900**. What does that mean?"),
            "opcoes": [op("Arredondamento normal, pode ignorar", "Normal rounding, ignore it", False, "Arredondamento dá centavos, não 900. Investigue.", "Rounding gives cents, not 900. Investigate."),
                       op("Tem um erro de 900 em algum lugar (num mês ou no total): é preciso investigar", "There's a 900 error somewhere (in a month or in the total): you need to investigate", True, "Isso: a checagem acendeu e já diz o tamanho do erro.", "Right: the check lit up and already tells you the size of the error."),
                       op("O modelo está todo errado", "The whole model is wrong", False, "Não necessariamente: pode ser um único número digitado errado.", "Not necessarily: it may be a single mistyped number.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("A planilha de receitas por trimestre não bate com o relatório do contador. A checagem está acesa. Conserte a entrada errada, conferindo com o documento.",
                           "The quarterly revenue spreadsheet doesn't match the accountant's report. The check is lit. Fix the wrong input, checking against the document.")],
            "dados": {"legenda": P("Relatório do contador · receita do ano, em R$", "Accountant's report · revenue for the year, in R$"),
                      "colunas": [P("período", "period"), P("receita (R$)", "revenue (R$)")],
                      "linhas": [["T1", 30000], ["T2", 32000], ["T3", 34000], ["T4", 36000], [P("ano", "year"), 132000]]},
            "previsao": {"pergunta": P("A checagem mostra **−30.600**. Qual entrada você suspeita?", "The check shows **−30,600**. Which input do you suspect?"),
                         "opcoes": [P("T1 (30.000)", "Q1 (30,000)"), P("T3 (3.400)", "Q3 (3,400)"), P("O total do ano (132.000)", "The year total (132,000)")], "certa": 1,
                         "explica": P("Faltam 30.600 na soma: exatamente 34.000 − 3.400. Um zero sumiu na digitação do T3.", "The sum is 30,600 short: exactly 34,000 − 3,400. A zero went missing when Q3 was typed.")},
            "bancada": {"tipo": "planilha", "titulo": P("Receita por trimestre", "Revenue by quarter"),
                        "instrucao": P("Corrija a entrada errada até a checagem fechar (dar zero).", "Fix the wrong input until the check closes (shows zero)."),
                        "celulas": [cel("B2", "Receita T1", "Q1 revenue", 30000), cel("B3", "Receita T2", "Q2 revenue", 32000), cel("B4", "Receita T3", "Q3 revenue", 3400),
                                    cel("B5", "Receita T4", "Q4 revenue", 36000), cel("B6", "Soma dos trimestres", "Sum of quarters", formula="=SUM(B2:B5)"),
                                    cel("B7", "Total do ano (contador)", "Year total (accountant)", 132000),
                                    cel("B8", "Checagem: soma − total", "Check: sum − total", formula="=B6-B7", check=True)],
                        "editaveis": ["B2", "B3", "B4", "B5"],
                        "meta": {"tipo": "checks", "valores": {"B4": 34000}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Compare cada trimestre da planilha com o relatório.", "Compare each quarter in the spreadsheet with the report."),
                       P("A diferença (30.600) é quanto falta. Qual trimestre está 30.600 abaixo do relatório?", "The difference (30,600) is what's missing. Which quarter is 30,600 below the report?"),
                       P("Exemplo resolvido: T3 foi digitado 3.400; o relatório diz 34.000. Corrigindo, a soma vira 132.000 e a checagem dá 0.", "Worked example: Q3 was typed as 3,400; the report says 34,000. Once fixed, the sum is 132,000 and the check shows 0.")],
            "regra": P("Toda soma importante ganha uma checagem contra o total de um documento. Se não der zero, a diferença diz o tamanho do erro.", "Every important sum gets a check against a document's total. If it isn't zero, the difference tells you the size of the error."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Na planilha do mês, custos são negativos. Eu lancei o aluguel de **R$ 4.000** como **+4.000**, por engano. Quanto o lucro do mês ficou errado?",
                           "In the monthly spreadsheet, costs are negative. I entered the **R$ 4,000** rent as **+4,000** by mistake. By how much is monthly profit wrong?")],
            "resposta": num(8000, 0.5, [(4000, 0.5, "Pense nos dois efeitos: deixou de descontar 4.000 e ainda somou 4.000.", "Think of both effects: 4,000 was not subtracted and 4,000 was added on top.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("O certo era −4.000. O Tino pôs +4.000. Qual a distância entre os dois?", "The right value was −4,000. Tino put +4,000. What's the distance between them?"),
                       P("De −4.000 até +4.000 são quantos reais?", "From −4,000 to +4,000 is how many reais?"),
                       P("Exemplo resolvido: +4.000 − (−4.000) = 8.000. O lucro ficou R$ 8.000 alto demais.", "Worked example: +4,000 − (−4,000) = 8,000. Profit came out R$ 8,000 too high.")],
            "regra": P("Erro de sinal aparece em dobro. Uma convenção de sinal única evita boa parte deles.", "A sign error shows up doubled. A single sign convention prevents most of them."),
        },
        {
            "quem": "fox",
            "pergunta": [P("Última conferência: o saldo de caixa calculado do Café Lume não bate com o **extrato do banco**. Ache a entrada que ficou diferente do extrato e corrija.",
                           "Last check: Café Lume's calculated cash balance doesn't match the **bank statement**. Find the input that differs from the statement and fix it.")],
            "dados": {"legenda": P("Extrato do banco · mês de março, em R$", "Bank statement · March, in R$"),
                      "colunas": [P("lançamento", "entry"), P("valor (R$)", "amount (R$)")],
                      "linhas": [[P("saldo inicial", "opening balance"), 20000], [P("recebimentos de vendas", "sales receipts"), 45000], [P("aluguel", "rent"), -4000],
                                 [P("fornecedores", "suppliers"), -9500], [P("salários", "salaries"), -12000], [P("saldo final", "closing balance"), 39500]]},
            "bancada": {"tipo": "planilha", "titulo": P("Caixa de março", "March cash"),
                        "instrucao": P("Corrija a entrada que não bate com o extrato até a checagem dar zero.", "Fix the input that doesn't match the statement until the check shows zero."),
                        "celulas": [cel("B2", "Saldo inicial", "Opening balance", 20000), cel("B3", "Entradas do mês", "Money in", 45000), cel("B4", "Saídas do mês", "Money out", 16000),
                                    cel("B5", "Saldo final calculado", "Calculated closing balance", formula="=B2+B3-B4"), cel("B6", "Saldo final no extrato", "Statement closing balance", 39500),
                                    cel("B7", "Checagem: calculado − extrato", "Check: calculated − statement", formula="=B5-B6", check=True)],
                        "editaveis": ["B2", "B3", "B4"],
                        "meta": {"tipo": "checks", "valores": {"B4": 25500}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Some as saídas do extrato: aluguel, fornecedores e salários.", "Add up the statement's outflows: rent, suppliers and salaries."),
                       P("A checagem mostra 9.500 a mais no calculado. Que lançamento do extrato vale 9.500?", "The check shows 9,500 extra in the calculation. Which statement entry is worth 9,500?"),
                       P("Exemplo resolvido: 4.000 + 9.500 + 12.000 = 25.500 de saídas. A planilha tinha 16.000: esqueceram os fornecedores.", "Worked example: 4,000 + 9,500 + 12,000 = 25,500 out. The spreadsheet had 16,000: suppliers were forgotten.")],
            "regra": P("Concilie com o documento: a checagem zerar não basta se o número corrigido não for o do extrato.", "Reconcile with the document: the check reaching zero isn't enough if the fixed number isn't the statement's."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso novo: o aluguel de um depósito é dividido entre **três lojas**, e as partes precisam somar **100%**. A checagem acendeu. Corrija pelo contrato.",
                       "New case: a warehouse's rent is split between **three shops**, and the shares must add up to **100%**. The check is lit. Fix it using the contract.")],
        "dados": {"legenda": P("Contrato de rateio do depósito", "Warehouse cost-sharing contract"),
                  "colunas": [P("loja", "shop"), P("parte do aluguel", "share of rent")],
                  "linhas": [["A", "40%"], ["B", "35%"], ["C", "25%"]]},
        "bancada": {"tipo": "planilha", "titulo": P("Rateio do depósito", "Warehouse split"),
                    "instrucao": P("Corrija a parte errada até a checagem dar zero.", "Fix the wrong share until the check shows zero."),
                    "celulas": [cel("B2", "Parte da loja A", "Shop A share", 0.40, fmt="pct"), cel("B3", "Parte da loja B", "Shop B share", 0.35, fmt="pct"),
                                cel("B4", "Parte da loja C", "Shop C share", 0.30, fmt="pct"), cel("B5", "Soma das partes", "Sum of shares", formula="=SUM(B2:B4)", fmt="pct"),
                                cel("B6", "Checagem: soma − 100%", "Check: sum − 100%", formula="=B5-1", fmt="pct", check=True)],
                    "editaveis": ["B2", "B3", "B4"],
                    "meta": {"tipo": "checks", "valores": {"B4": 0.25}}},
        "resposta": {"tipo": "meta"},
        "pistas": [P("Quanto a soma passa de 100%?", "By how much does the sum go over 100%?"),
                   P("Compare cada loja com o contrato.", "Compare each shop with the contract."),
                   P("Exemplo resolvido: 40% + 35% + 30% = 105%. O contrato diz 25% para a loja C. Corrigindo, a soma dá 100% e a checagem, 0.", "Worked example: 40% + 35% + 30% = 105%. The contract says 25% for shop C. Once fixed, the sum is 100% and the check, 0.")],
        "regra": P("Partes de um todo ganham uma checagem “soma − 100%”. Funciona para rateios, mix de vendas e cenários com pesos.", "Parts of a whole get a “sum − 100%” check. It works for cost splits, sales mix and weighted scenarios."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Num modelo de 60 meses, onde as checagens ajudam mais?", "In a 60-month model, where do checks help most?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Numa aba de checagens que junta todas e mostra um alerta geral no topo", "In a checks tab that gathers them all and shows an overall alert at the top", True, "Isso: um único sinal diz se algo, em qualquer lugar, deixou de fechar.", "Right: a single signal tells you if anything, anywhere, stopped adding up."),
                     op("Em lugar nenhum: basta revisar à mão uma vez por ano", "Nowhere: reviewing by hand once a year is enough", False, "Em centenas de fórmulas, a revisão à mão deixa passar erros.", "Across hundreds of formulas, manual review lets errors slip through.")]}}],
    "diario": P("Checagem é uma fórmula que deve dar zero: soma das partes − total, calculado − extrato, soma das partes − 100%. Se acender, a diferença diz o tamanho do erro. Concilie com o documento e siga uma convenção de sinal única (erro de sinal aparece em dobro).",
                "A check is a formula that should be zero: sum of parts − total, calculated − statement, sum of shares − 100%. If it lights up, the difference tells you the size of the error. Reconcile with the document and follow a single sign convention (a sign error shows up doubled)."),
}

# ===================================================================================================
# MUNDO 03 · TIME VALUE
# ===================================================================================================
assert round(1000 * 1.1 ** 2, 2) == 1210 and 1000 * (1 + 0.1 * 20) == 3000 and round(1000 * 1.1 ** 20, 2) == 6727.5
assert 1.12 ** 6 < 2 < 1.13 ** 6
juros = {
    "id": "um-real-hoje-vale-mais", "mundo": "03", "quem": "fox",
    "titulo": P("Um real hoje vale mais", "A real today is worth more"),
    "seo": {"slug": "juros-simples-e-compostos",
            "titulo": P("Juros simples e compostos: aula grátis", "Simple and compound interest: free lesson"),
            "descricao": P("Aprenda juros simples e compostos, valor presente, valor futuro e a regra de 72, comparando as duas curvas num gráfico interativo.",
                           "Learn simple and compound interest, present and future value and the rule of 72, comparing both curves on an interactive chart.")},
    "abertura": P("O comitê precisa comparar dinheiro que entra em datas diferentes: um pagamento hoje, outro daqui a três anos. A Fox desenha uma linha no quadro: “Antes de somar valores de datas diferentes, a gente precisa falar de tempo”.",
                  "The committee needs to compare money that comes in on different dates: one payment today, another in three years. Fox draws a line on the board: “Before adding values from different dates, we need to talk about time”."),
    "licao": {
        "ideia": [P("Um real hoje vale mais que um real daqui a um ano: hoje ele pode render. Quem empresta cobra **juros** pelo tempo.",
                    "A real today is worth more than a real a year from now: today it can earn. Whoever lends charges **interest** for the time."),
                  P("**Juros simples** incidem só sobre o valor inicial. **Juros compostos** incidem sobre o saldo, que já inclui os juros anteriores: juros sobre juros. Por isso o valor futuro é **VF = VP × (1 + i)ⁿ**.",
                    "**Simple interest** applies only to the starting amount. **Compound interest** applies to the balance, which already includes earlier interest: interest on interest. That's why future value is **FV = PV × (1 + i)ⁿ**.")],
        "termos": [
            termo("Valor presente (VP)", "Present value (PV)", "Quanto um valor vale hoje, na data zero.", "What an amount is worth today, at date zero.",
                  "O dinheiro que você tem na mão agora.", "The money in your hand right now.",
                  "Os R$ 300 mil que a Praça Aurora investe hoje.", "The R$ 300k Praça Aurora invests today."),
            termo("Valor futuro (VF)", "Future value (FV)", "Quanto um valor de hoje vira depois de n períodos rendendo a uma taxa.", "What today's amount becomes after n periods earning at a rate.",
                  "Quanto a poupança terá daqui a 5 anos.", "How much the savings will hold in 5 years.",
                  "R$ 1.000 a 10% ao ano viram R$ 1.210 em 2 anos.", "R$ 1,000 at 10% a year becomes R$ 1,210 in 2 years."),
            termo("Taxa de juros", "Interest rate", "O rendimento por período, sempre com o período junto: 10% ao ano, 1% ao mês.", "The return per period, always stated with its period: 10% a year, 1% a month.",
                  "O “x% ao mês” do cartão de crédito.", "The credit card's “x% a month”.",
                  "A taxa de 12% ao ano que o comitê exige.", "The 12% a year rate the committee requires."),
            termo("Juros compostos", "Compound interest", "Juros calculados sobre o saldo, que inclui os juros já ganhos. Crescem cada vez mais rápido.", "Interest calculated on the balance, which includes interest already earned. It grows faster and faster.",
                  "Uma bola de neve que pega mais neve quanto maior fica.", "A snowball that picks up more snow the bigger it gets.",
                  "Em 20 anos a 10%, R$ 1.000 viram R$ 6.727 compostos contra R$ 3.000 simples.", "Over 20 years at 10%, R$ 1,000 becomes R$ 6,727 compounded against R$ 3,000 simple."),
        ],
        "exemplo": {
            "contexto": P("**R$ 1.000** aplicados a **10% ao ano**, por 2 anos.", "**R$ 1,000** invested at **10% a year**, for 2 years."),
            "passos": [P("**Simples:** 10% de 1.000 = 100 por ano. Em 2 anos, 1.000 + 200 = **R$ 1.200**.", "**Simple:** 10% of 1,000 = 100 a year. In 2 years, 1,000 + 200 = **R$ 1,200**."),
                       P("**Compostos, ano 1:** 1.000 × 1,10 = 1.100.", "**Compound, year 1:** 1,000 × 1.10 = 1,100."),
                       P("**Compostos, ano 2:** 1.100 × 1,10 = **R$ 1.210**. Os R$ 10 a mais são juros sobre os juros do ano 1.", "**Compound, year 2:** 1,100 × 1.10 = **R$ 1,210**. The extra R$ 10 is interest on year 1's interest.")],
            "conclusao": P("Em 2 anos a diferença é pequena. Em 20, o composto passa do dobro do simples. Modelos financeiros usam juros compostos.", "Over 2 years the gap is small. Over 20, compound is more than double simple. Financial models use compound interest."),
        },
        "confira": {
            "pergunta": P("**R$ 100** a **10% ao ano**, juros compostos, por **2 anos**. Quanto no fim?", "**R$ 100** at **10% a year**, compound, for **2 years**. How much at the end?"),
            "opcoes": [op("R$ 120", "R$ 120", False, "Isso é juros simples: 10 + 10.", "That's simple interest: 10 + 10."),
                       op("R$ 121", "R$ 121", True, "Isso: 100 × 1,1 × 1,1 = 121.", "Right: 100 × 1.1 × 1.1 = 121."),
                       op("R$ 110", "R$ 110", False, "Isso é um ano só.", "That's just one year.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Para começar: **R$ 1.000** por **2 anos** a **10% ao ano**, juros compostos. Qual o valor futuro?", "To start: **R$ 1,000** for **2 years** at **10% a year**, compound. What's the future value?")],
            "resposta": num(1210, 0.5, [(1200, 0.5, "Esse é o resultado com juros simples. No composto, o ano 2 rende sobre 1.100.", "That's the simple-interest result. With compounding, year 2 earns on 1,100.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Ano 1: 1.000 × 1,10.", "Year 1: 1,000 × 1.10."),
                       P("Ano 2: o resultado do ano 1 × 1,10.", "Year 2: year 1's result × 1.10."),
                       P("Exemplo resolvido: 1.000 × 1,1² = 1.000 × 1,21 = R$ 1.210.", "Worked example: 1,000 × 1.1² = 1,000 × 1.21 = R$ 1,210.")],
            "regra": P("Composto: VF = VP × (1 + i)ⁿ. Cada período rende sobre o saldo, juros inclusos.", "Compound: FV = PV × (1 + i)ⁿ. Each period earns on the balance, interest included."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Simples ou composto, tanto faz: a diferença é só uns trocados, né?", "Simple or compound, it doesn't matter: the difference is just pocket change, right?")],
            "previsao": {"pergunta": P("Com **R$ 1.000** a **10% ao ano** por **20 anos**, o composto termina com…", "With **R$ 1,000** at **10% a year** for **20 years**, compound ends up with…"),
                         "opcoes": [P("Uns 10% a mais que o simples", "About 10% more than simple"), P("Mais que o dobro do simples", "More than double simple"), P("O mesmo que o simples", "The same as simple")], "certa": 1,
                         "explica": P("Simples: R$ 3.000. Composto: R$ 6.727. Juros sobre juros fazem a curva acelerar com o tempo.", "Simple: R$ 3,000. Compound: R$ 6,727. Interest on interest makes the curve speed up over time.")},
            "bancada": {"tipo": "juros", "titulo": P("Simples contra compostos", "Simple against compound"),
                        "instrucao": P("Mexa na taxa e no prazo. Depois ache a **menor taxa inteira** que **dobra** os R$ 1.000 em **6 anos** com juros compostos.", "Move the rate and the term. Then find the **smallest whole rate** that **doubles** the R$ 1,000 in **6 years** with compound interest."),
                        "principal": 1000, "taxa": 10, "anos": 20, "taxaMax": 20, "anosMax": 30,
                        "meta": {"ano": 6, "serie": "composto", "min": 2000, "taxaMaxima": 13}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("A **regra de 72** diz: anos para dobrar ≈ 72 ÷ taxa. Em quanto tempo dobra um dinheiro a **8% ao ano**?", "The **rule of 72** says: years to double ≈ 72 ÷ rate. How long does money take to double at **8% a year**?"), "opcoes": [
                op("Uns 9 anos", "About 9 years", True, "Isso: 72 ÷ 8 = 9 (na conta exata, 9,006).", "Right: 72 ÷ 8 = 9 (exactly, 9.006)."),
                op("12,5 anos", "12.5 years", False, "Isso é 100 ÷ 8, o tempo com juros simples.", "That's 100 ÷ 8, the time with simple interest."),
                op("8 anos", "8 years", False, "A regra divide 72 pela taxa.", "The rule divides 72 by the rate.")]},
            "pistas": [P("Ponha o prazo em 6 anos e suba a taxa de 1 em 1.", "Set the term to 6 years and raise the rate one point at a time."),
                       P("A 12% ao ano ainda falta um pouco (R$ 1.974).", "At 12% a year it's still a bit short (R$ 1,974)."),
                       P("Exemplo resolvido: a 13% ao ano, 1.000 × 1,13⁶ ≈ R$ 2.082. É a menor taxa inteira que dobra em 6 anos. A regra de 72 dava 72 ÷ 6 = 12%, quase lá.", "Worked example: at 13% a year, 1,000 × 1.13⁶ ≈ R$ 2,082. It's the smallest whole rate that doubles in 6 years. The rule of 72 gave 72 ÷ 6 = 12%, almost there.")],
            "regra": P("No longo prazo, juros compostos se afastam muito dos simples. Regra de 72: anos para dobrar ≈ 72 ÷ taxa (% por período).", "Over the long run, compound interest pulls far away from simple. Rule of 72: years to double ≈ 72 ÷ rate (% per period)."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Agora o caminho de volta. Você vai receber **R$ 13.310 daqui a 3 anos**. Com taxa de **10% ao ano**, quanto isso vale **hoje**?",
                           "Now the way back. You'll receive **R$ 13,310 in 3 years**. At a rate of **10% a year**, what's that worth **today**?")],
            "resposta": num(10000, 0.5, [(13310 / 1.3, 1, "Você descontou com juros simples (÷ 1,3). Com compostos, divide por 1,1 três vezes.", "You discounted with simple interest (÷ 1.3). With compounding, divide by 1.1 three times."),
                                         (13310 * 0.7, 1, "Tirar 30% não é o mesmo que descontar. Divida por 1,1³.", "Taking off 30% isn't the same as discounting. Divide by 1.1³.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Se VF = VP × 1,1³, então VP = VF ÷ 1,1³.", "If FV = PV × 1.1³, then PV = FV ÷ 1.1³."),
                       P("1,1³ = 1,331.", "1.1³ = 1.331."),
                       P("Exemplo resolvido: 13.310 ÷ 1,331 = R$ 10.000. Esse é o valor presente.", "Worked example: 13,310 ÷ 1.331 = R$ 10,000. That's the present value.")],
            "regra": P("Descontar é o caminho inverso de render: VP = VF ÷ (1 + i)ⁿ.", "Discounting is the reverse of earning: PV = FV ÷ (1 + i)ⁿ."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso novo, em meses: uma aplicação rende **1% ao mês**, juros compostos. Quanto **R$ 5.000** viram em **12 meses**?",
                       "New case, in months: an investment earns **1% a month**, compound. What does **R$ 5,000** become in **12 months**?")],
        "resposta": num(5000 * 1.01 ** 12, 1, [(5600, 1, "Isso é juros simples (1% × 12 = 12%). Com compostos, 1,01 elevado a 12.", "That's simple interest (1% × 12 = 12%). With compounding, 1.01 to the power of 12.")], casas=2, unidade=("R$", "R$")),
        "pistas": [P("A fórmula é a mesma; o período agora é o mês.", "The formula is the same; the period is now the month."),
                   P("VF = 5.000 × 1,01¹².", "FV = 5,000 × 1.01¹²."),
                   P("Exemplo resolvido: 1,01¹² ≈ 1,126825; 5.000 × 1,126825 ≈ R$ 5.634,13.", "Worked example: 1.01¹² ≈ 1.126825; 5,000 × 1.126825 ≈ R$ 5,634.13.")],
        "regra": P("A fórmula vale para qualquer período, desde que taxa e prazo estejam no mesmo período.", "The formula works for any period, as long as rate and term are in the same period."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Por que R$ 100 hoje valem mais que R$ 100 daqui a um ano?", "Why is R$ 100 today worth more than R$ 100 a year from now?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Porque hoje o dinheiro pode render juros até lá", "Because today the money can earn interest until then", True, "Isso: é o valor do dinheiro no tempo (e ainda há inflação e risco).", "Right: that's the time value of money (and there's also inflation and risk)."),
                     op("Não valem: R$ 100 são sempre R$ 100", "They aren't: R$ 100 is always R$ 100", False, "Em datas diferentes, não. Hoje ele pode render.", "Not on different dates. Today it can earn.")]}}],
    "diario": P("Um real hoje vale mais que um real amanhã. Juros compostos rendem sobre o saldo: VF = VP × (1 + i)ⁿ, e o caminho de volta é VP = VF ÷ (1 + i)ⁿ. Taxa e prazo no mesmo período. Regra de 72: anos para dobrar ≈ 72 ÷ taxa.",
                "A real today is worth more than a real tomorrow. Compound interest earns on the balance: FV = PV × (1 + i)ⁿ, and the way back is PV = FV ÷ (1 + i)ⁿ. Rate and term in the same period. Rule of 72: years to double ≈ 72 ÷ rate."),
}

# ---------------------------------------------------------------------------------------------------
PRACA = [-300000, 100000, 100000, 100000, 100000]
VPL_PRACA = vpl(0.12, PRACA)
TIR_PRACA = tir(PRACA) * 100
assert round(VPL_PRACA, 2) == 3734.93 and round(TIR_PRACA, 2) == 12.59
assert abs(vpl(0.1255, PRACA)) < 400 and abs(vpl(0.126, PRACA)) < 400
VPL_85 = vpl(0.12, [-300000] + [85000] * 4)
VPL_LAV = vpl(0.10, [-50000, 20000, 20000, 20000])
assert round(VPL_85, 2) == -41825.31 and round(VPL_LAV, 2) == -262.96
FLUXO_PRACA = {"tipo": "fluxo", "fluxos": PRACA, "taxa": 12, "taxaMax": 30, "passo": 0.05, "periodo": P("ano", "year")}
vpl_licao = {
    "id": "trazendo-o-futuro-para-hoje", "mundo": "03", "quem": "fox",
    "titulo": P("Trazendo o futuro para hoje", "Bringing the future to today"),
    "seo": {"slug": "vpl-e-tir",
            "titulo": P("VPL e TIR, valor presente líquido: aula grátis", "NPV and IRR, net present value: free lesson"),
            "descricao": P("Aprenda VPL e TIR do zero: desenhe a linha do tempo dos fluxos de caixa e mexa na taxa de desconto de um projeto fictício até o VPL zerar.",
                           "Learn NPV and IRR from scratch: draw the cash flow timeline and move a fictional project's discount rate until NPV hits zero.")},
    "abertura": P("Chegou o primeiro caso de verdade do comitê: a Praça Aurora quer abrir um novo espaço numa concessão comercial. Investe R$ 300 mil hoje e espera R$ 100 mil por ano, por quatro anos. A Fox pega o giz: “Primeiro, a linha do tempo”.",
                  "The committee's first real case has arrived: Praça Aurora wants to open a new space in a retail concession. It invests R$ 300k today and expects R$ 100k a year for four years. Fox picks up the chalk: “First, the timeline”."),
    "licao": {
        "ideia": [P("Para comparar dinheiro de datas diferentes, traga tudo para a **mesma data**, hoje, descontando cada fluxo: VP = fluxo ÷ (1 + i)ᵗ.",
                    "To compare money from different dates, bring it all to the **same date**, today, discounting each flow: PV = flow ÷ (1 + i)ᵗ."),
                  P("O **VPL** soma esses valores presentes, com o investimento negativo na data zero. VPL positivo: o projeto rende mais que a taxa exigida. A **TIR** é a taxa que faz o VPL dar zero. E sempre: desenhe a **linha do tempo** antes de calcular.",
                    "**NPV** adds up those present values, with the investment negative at date zero. Positive NPV: the project earns more than the required rate. **IRR** is the rate that makes NPV zero. And always: draw the **timeline** before calculating.")],
        "termos": [
            termo("Linha do tempo", "Timeline", "O desenho dos fluxos em suas datas: saídas para baixo, entradas para cima. Evita errar quando cada fluxo acontece.", "A drawing of the flows on their dates: outflows down, inflows up. It stops you getting wrong when each flow happens.",
                  "Um calendário com as parcelas de uma compra.", "A calendar with the instalments of a purchase.",
                  "Ano 0: −300 mil; anos 1 a 4: +100 mil, no fim de cada ano.", "Year 0: −300k; years 1 to 4: +100k, at the end of each year."),
            termo("Taxa de desconto", "Discount rate", "O retorno mínimo exigido para aceitar o projeto, usado para trazer os fluxos a valor presente.", "The minimum return required to accept the project, used to bring flows to present value.",
                  "O quanto você ganharia deixando o dinheiro aplicado.", "What you'd earn by leaving the money invested.",
                  "O comitê exige 12% ao ano (taxa hipotética do caso).", "The committee requires 12% a year (the case's hypothetical rate)."),
            termo("VPL", "NPV", "Valor presente líquido: soma dos valores presentes de todos os fluxos, investimento incluído.", "Net present value: the sum of the present values of all flows, investment included.",
                  "Se trocar tudo por dinheiro de hoje, sobra ou falta?", "If you swap everything for today's money, is there a surplus or a shortfall?",
                  "VPL da Praça Aurora a 12%: cerca de R$ 3.735.", "Praça Aurora's NPV at 12%: about R$ 3,735."),
            termo("TIR", "IRR", "Taxa interna de retorno: a taxa que zera o VPL. Se for maior que a taxa exigida, o VPL é positivo.", "Internal rate of return: the rate that brings NPV to zero. If it's above the required rate, NPV is positive.",
                  "O rendimento “embutido” no projeto.", "The return “built into” the project.",
                  "TIR da Praça Aurora: cerca de 12,59% ao ano.", "Praça Aurora's IRR: about 12.59% a year."),
        ],
        "exemplo": {
            "contexto": P("Praça Aurora: **−R$ 300.000** hoje e **+R$ 100.000** no fim de cada ano, por 4 anos, sem valor residual. Taxa: **12% ao ano**.",
                          "Praça Aurora: **−R$ 300,000** today and **+R$ 100,000** at the end of each year, for 4 years, no residual value. Rate: **12% a year**."),
            "bancada": {**FLUXO_PRACA, "titulo": P("Linha do tempo da Praça Aurora", "Praça Aurora timeline"), "editavel": False},
            "passos": [P("Ano 1: 100.000 ÷ 1,12 = 89.286. Ano 2: 100.000 ÷ 1,12² = 79.719.", "Year 1: 100,000 ÷ 1.12 = 89,286. Year 2: 100,000 ÷ 1.12² = 79,719."),
                       P("Ano 3: 71.178. Ano 4: 63.552. Somando: **303.735**.", "Year 3: 71,178. Year 4: 63,552. Adding up: **303,735**."),
                       P("VPL = 303.735 − 300.000 = **R$ 3.735**. Positivo, mas por pouco.", "NPV = 303,735 − 300,000 = **R$ 3,735**. Positive, but barely.")],
            "conclusao": P("Os R$ 400 mil recebidos valem só R$ 303,7 mil hoje. O projeto passa nos 12%, com uma folga pequena. Premissas fictícias, não recomendação de investimento.",
                           "The R$ 400k received is worth only R$ 303.7k today. The project clears 12%, with a small margin. Fictional assumptions, not investment advice."),
        },
        "confira": {
            "pergunta": P("O VPL da Praça Aurora a 12% deu **R$ 3.735**. Isso quer dizer…", "Praça Aurora's NPV at 12% came to **R$ 3,735**. That means…"),
            "opcoes": [op("O projeto lucra R$ 3.735 por ano", "The project makes R$ 3,735 a year", False, "VPL não é lucro anual: é o que sobra, em dinheiro de hoje, depois de pagar o investimento e os 12%.", "NPV isn't annual profit: it's what's left, in today's money, after paying back the investment and the 12%."),
                       op("O projeto rende um pouco mais que os 12% exigidos", "The project earns a little more than the required 12%", True, "Isso: VPL positivo = rende acima da taxa. A TIR é 12,59%, logo acima.", "Right: positive NPV = earns above the rate. IRR is 12.59%, just above."),
                       op("O projeto rende exatamente 12%", "The project earns exactly 12%", False, "Exatamente 12% daria VPL zero.", "Exactly 12% would give zero NPV.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Um fluxo de cada vez. Quanto valem **hoje** os **R$ 100.000** que chegam **daqui a 1 ano**, a **12% ao ano**?", "One flow at a time. What are the **R$ 100,000** arriving **in 1 year** worth **today**, at **12% a year**?")],
            "resposta": num(100000 / 1.12, 1, [(88000, 1, "Tirar 12% não é descontar. Divida por 1,12.", "Taking off 12% isn't discounting. Divide by 1.12."),
                                               (112000, 1, "Você levou para o futuro. Para trazer a hoje, divida.", "You moved it to the future. To bring it to today, divide.")], casas=2, unidade=("R$", "R$")),
            "pistas": [P("VP = fluxo ÷ (1 + i)ᵗ, com t = 1.", "PV = flow ÷ (1 + i)ᵗ, with t = 1."),
                       P("100.000 ÷ 1,12.", "100,000 ÷ 1.12."),
                       P("Exemplo resolvido: 100.000 ÷ 1,12 ≈ R$ 89.285,71.", "Worked example: 100,000 ÷ 1.12 ≈ R$ 89,285.71.")],
            "regra": P("Cada fluxo é descontado pela sua data: ÷ (1 + i) elevado ao número de períodos até ele.", "Each flow is discounted by its date: ÷ (1 + i) raised to the number of periods until it."),
        },
        {
            "quem": "vera",
            "pergunta": [P("VPL positivo a 12%, ótimo. Mas eu quero saber **até que taxa** esse projeto aguenta. Ache a taxa em que o VPL zera.", "Positive NPV at 12%, great. But I want to know **up to what rate** this project holds. Find the rate where NPV is zero.")],
            "previsao": {"pergunta": P("Se a taxa exigida subir de 12% para 15%, o VPL…", "If the required rate rises from 12% to 15%, NPV…"),
                         "opcoes": [P("Sobe", "Rises"), P("Cai e fica negativo", "Falls and turns negative"), P("Não muda: os fluxos são os mesmos", "Doesn't change: the flows are the same")], "certa": 1,
                         "explica": P("Taxa maior desconta mais os fluxos futuros. A 15% o VPL vai a cerca de −R$ 14.502.", "A higher rate discounts future flows more. At 15% NPV goes to about −R$ 14,502.")},
            "bancada": {**FLUXO_PRACA, "titulo": P("Linha do tempo da Praça Aurora", "Praça Aurora timeline"),
                        "instrucao": P("Mexa na taxa até o VPL ficar perto de zero (entre −R$ 400 e +R$ 400).", "Move the rate until NPV is close to zero (between −R$ 400 and +R$ 400)."),
                        "meta": {"tipo": "zero", "tol": 400}},
            "esperarMeta": True,
            "resposta": num(TIR_PRACA, 0.05, [(12, 0.04, "12% é a taxa exigida, onde o VPL ainda é positivo. A TIR é onde ele zera.", "12% is the required rate, where NPV is still positive. IRR is where it hits zero."),
                                              (100000 / 300000 * 100, 0.5, "100 ÷ 300 ignora o tempo. A TIR é a taxa que zera o VPL na linha do tempo.", "100 ÷ 300 ignores time. IRR is the rate that zeros NPV on the timeline.")],
                            casas=2, unidade=("% ao ano", "% a year"), pergunta=("Então, qual é a TIR do projeto, em % ao ano (duas casas)?", "So what is the project's IRR, in % a year (two decimals)?")),
            "pistas": [P("Comece em 12% e suba aos poucos: o VPL vai diminuindo.", "Start at 12% and go up gradually: NPV keeps falling."),
                       P("Entre 12,5% e 12,7% o VPL troca de sinal.", "Between 12.5% and 12.7% NPV changes sign."),
                       P("Exemplo resolvido: a 12,60% o VPL dá cerca de −R$ 64. A TIR é ≈ 12,59% ao ano.", "Worked example: at 12.60% NPV is about −R$ 64. IRR ≈ 12.59% a year.")],
            "regra": P("A TIR é a taxa que zera o VPL. TIR acima da taxa exigida ⇔ VPL positivo (para um investimento seguido de entradas).", "IRR is the rate that zeros NPV. IRR above the required rate ⇔ positive NPV (for an investment followed by inflows)."),
        },
        {
            "quem": "tino",
            "pergunta": [P("E se a demanda vier mais fraca e o fluxo cair para **R$ 85.000 por ano**, nos mesmos 4 anos, a 12%? Qual fica o VPL?",
                           "What if demand comes in weaker and the flow drops to **R$ 85,000 a year**, over the same 4 years, at 12%? What's the NPV then?")],
            "resposta": num(VPL_85, 2, [(85000 * 4 - 300000, 2, "Assim você somou sem descontar. Cada R$ 85 mil precisa ser trazido a hoje.", "That adds without discounting. Each R$ 85k has to be brought to today."),
                                        (VPL_PRACA * 0.85, 2, "O VPL não cai na mesma proporção dos fluxos: o investimento de R$ 300 mil continua inteiro.", "NPV doesn't fall in proportion to the flows: the R$ 300k investment stays whole.")],
                            casas=2, unidade=("R$", "R$")),
            "pistas": [P("Os 4 fatores de desconto a 12% somam 3,0373 (o fator de anuidade).", "The 4 discount factors at 12% add up to 3.0373 (the annuity factor)."),
                       P("VPL = 85.000 × 3,0373 − 300.000.", "NPV = 85,000 × 3.0373 − 300,000."),
                       P("Exemplo resolvido: 85.000 × 3,037349 = 258.174,69; menos 300.000 = −R$ 41.825,31.", "Worked example: 85,000 × 3.037349 = 258,174.69; minus 300,000 = −R$ 41,825.31.")],
            "concluir": P("Uma queda de 15% na demanda tira o VPL de +R$ 3.735 para −R$ 41.825. A margem pequena pede teste de sensibilidade antes de qualquer recomendação.",
                          "A 15% drop in demand takes NPV from +R$ 3,735 to −R$ 41,825. The small margin calls for a sensitivity test before any recommendation."),
            "regra": P("VPL positivo e pequeno é frágil: teste o que acontece se a premissa principal (demanda) piorar.", "A small positive NPV is fragile: test what happens if the main assumption (demand) gets worse."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso novo: uma **lavanderia** investe **R$ 50.000** hoje e recebe **R$ 20.000** no fim de cada um dos próximos **3 anos**. Taxa de **10% ao ano**. Qual o VPL?",
                       "New case: a **laundry** invests **R$ 50,000** today and receives **R$ 20,000** at the end of each of the next **3 years**. Rate: **10% a year**. What's the NPV?")],
        "resposta": num(VPL_LAV, 2, [(10000, 2, "Isso é 3 × 20.000 − 50.000, sem descontar. Traga cada fluxo a hoje.", "That's 3 × 20,000 − 50,000, without discounting. Bring each flow to today."),
                                     (20000 * (1 + 1.1 + 1.21) - 50000, 2, "Você multiplicou em vez de dividir. Valor presente divide por (1 + i)ᵗ.", "You multiplied instead of dividing. Present value divides by (1 + i)ᵗ.")],
                     casas=2, unidade=("R$", "R$")),
        "pistas": [P("Desenhe: ano 0 = −50.000; anos 1, 2 e 3 = +20.000.", "Draw it: year 0 = −50,000; years 1, 2 and 3 = +20,000."),
                   P("20.000 ÷ 1,1 + 20.000 ÷ 1,21 + 20.000 ÷ 1,331.", "20,000 ÷ 1.1 + 20,000 ÷ 1.21 + 20,000 ÷ 1.331."),
                   P("Exemplo resolvido: 18.181,82 + 16.528,93 + 15.026,30 = 49.737,04; menos 50.000 = −R$ 262,96. Por pouco, o projeto não paga os 10%.", "Worked example: 18,181.82 + 16,528.93 + 15,026.30 = 49,737.04; minus 50,000 = −R$ 262.96. By a hair, the project doesn't pay the 10%.")],
        "regra": P("Recebe R$ 60 mil por R$ 50 mil e mesmo assim o VPL é negativo: o tempo custa. Sempre desconte antes de comparar.", "It gets R$ 60k back for R$ 50k and NPV is still negative: time costs. Always discount before comparing."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Um projeto tem TIR de 9% e o comitê exige 12%. O VPL a 12% é…", "A project has a 9% IRR and the committee requires 12%. NPV at 12% is…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Negativo", "Negative", True, "Isso: a TIR abaixo da taxa exigida dá VPL negativo.", "Right: IRR below the required rate gives negative NPV."),
                     op("Positivo", "Positive", False, "Só seria positivo se a TIR passasse dos 12%.", "It would only be positive if IRR were above 12%.")]}}],
    "diario": P("Desenhe a linha do tempo. Traga cada fluxo a hoje: VP = fluxo ÷ (1 + i)ᵗ. VPL = soma dos VPs com o investimento; positivo, rende acima da taxa. TIR é a taxa que zera o VPL. VPL pequeno é frágil: teste a sensibilidade.",
                "Draw the timeline. Bring each flow to today: PV = flow ÷ (1 + i)ᵗ. NPV = sum of PVs including the investment; positive means it earns above the rate. IRR is the rate that zeros NPV. A small NPV is fragile: test the sensitivity."),
}

# ===================================================================================================
# MUNDO 04 · ECONOMY
# ===================================================================================================
REAL_10_4 = (1.10 / 1.04 - 1) * 100
REAL_6_7 = (1.06 / 1.07 - 1) * 100
assert round(REAL_10_4, 2) == 5.77 and round(REAL_6_7, 2) == -0.93
assert 40 - 30 - (1.40 / 1.30 - 1) * 100 > 2
inflacao = {
    "id": "juros-reais-e-nominais", "mundo": "04", "quem": "fox",
    "titulo": P("Juros reais e nominais", "Real and nominal rates"),
    "seo": {"slug": "juros-reais-e-nominais",
            "titulo": P("Juros reais e nominais, inflação: aula grátis", "Real and nominal interest, inflation: free lesson"),
            "descricao": P("Aprenda a calcular o juro real pela fórmula certa, por que “nominal menos inflação” engana e como não misturar fluxo real com taxa nominal.",
                           "Learn to compute the real rate with the right formula, why “nominal minus inflation” misleads and how not to mix real flows with a nominal rate.")},
    "abertura": P("O comitê recebeu dois relatórios: um diz que um investimento rendeu 10% ao ano, o outro que o ganho foi de 5,8%. Os dois estão certos. A Vera explica: “Um fala em reais do contrato; o outro, em poder de compra”.",
                  "The committee received two reports: one says an investment earned 10% a year, the other that the gain was 5.8%. Both are right. Vera explains: “One speaks in the contract's reais; the other, in purchasing power”."),
    "licao": {
        "ideia": [P("**Inflação** faz o mesmo real comprar menos com o tempo. A **taxa nominal** é o que o contrato paga em reais; a **taxa real** é o ganho de poder de compra.",
                    "**Inflation** makes the same real buy less over time. The **nominal rate** is what the contract pays in reais; the **real rate** is the gain in purchasing power."),
                  P("Elas se ligam por multiplicação: **(1 + nominal) = (1 + real) × (1 + inflação)**. Por isso o real é uma divisão, não uma subtração. E a regra de ouro: fluxo nominal com taxa nominal; fluxo real com taxa real.",
                    "They're linked by multiplication: **(1 + nominal) = (1 + real) × (1 + inflation)**. So the real rate is a division, not a subtraction. And the golden rule: nominal flows with a nominal rate; real flows with a real rate.")],
        "termos": [
            termo("Inflação", "Inflation", "Aumento geral de preços num período. No Brasil, o índice oficial é o IPCA.", "A general rise in prices over a period. In Brazil, the official index is the IPCA.",
                  "O mesmo carrinho de mercado custando mais a cada ano.", "The same shopping basket costing more each year.",
                  "Inflação de 4% ao ano: o que custava R$ 100 passa a R$ 104.", "4% annual inflation: what cost R$ 100 now costs R$ 104."),
            termo("Taxa nominal", "Nominal rate", "A taxa que aparece no contrato, em reais correntes, sem tirar a inflação.", "The rate on the contract, in current reais, without removing inflation.",
                  "O “rende 10% ao ano” do anúncio.", "The ad's “earns 10% a year”.",
                  "A taxa de 12% do comitê é nominal, em reais.", "The committee's 12% rate is nominal, in reais."),
            termo("Taxa real", "Real rate", "O ganho de poder de compra: (1 + nominal) ÷ (1 + inflação) − 1.", "The gain in purchasing power: (1 + nominal) ÷ (1 + inflation) − 1.",
                  "Quanto a mais você consegue comprar depois de um ano.", "How much more you can buy after a year.",
                  "10% nominais com 4% de inflação dão 5,77% reais.", "10% nominal with 4% inflation gives 5.77% real."),
            termo("Preços correntes e constantes", "Current and constant prices", "**Correntes**: valores de cada ano, com inflação (nominais). **Constantes**: tudo a preços de uma data-base (reais).", "**Current**: each year's values, with inflation (nominal). **Constant**: everything at a base date's prices (real).",
                  "“Em dinheiro de 2026” é preço constante.", "“In 2026 money” means constant prices.",
                  "Fluxos a preços de hoje pedem taxa real.", "Flows at today's prices call for a real rate."),
        ],
        "exemplo": {
            "contexto": P("Uma aplicação paga **10% ao ano** e a inflação do ano foi **4%**. Qual o ganho real?", "An investment pays **10% a year** and inflation for the year was **4%**. What's the real gain?"),
            "passos": [P("R$ 100 viram R$ 110 em reais do contrato.", "R$ 100 becomes R$ 110 in contract reais."),
                       P("A cesta que custava R$ 100 agora custa R$ 104.", "The basket that cost R$ 100 now costs R$ 104."),
                       P("Poder de compra: 110 ÷ 104 = 1,0577 → **5,77% reais**, não 6%.", "Purchasing power: 110 ÷ 104 = 1.0577 → **5.77% real**, not 6%.")],
            "conclusao": P("O atalho 10 − 4 = 6 erra pouco com taxas baixas e muito com taxas altas. Use a divisão.", "The 10 − 4 = 6 shortcut is slightly off with low rates and way off with high ones. Use the division."),
        },
        "confira": {
            "pergunta": P("Uma aplicação rendeu **8%** e a inflação foi **8%**. Qual o ganho real?", "An investment earned **8%** and inflation was **8%**. What's the real gain?"),
            "opcoes": [op("0%", "0%", True, "Isso: 1,08 ÷ 1,08 = 1. O dinheiro cresceu, mas compra o mesmo.", "Right: 1.08 ÷ 1.08 = 1. The money grew, but buys the same."),
                       op("8%", "8%", False, "8% é o nominal. A inflação comeu tudo.", "8% is nominal. Inflation ate all of it."),
                       op("16%", "16%", False, "Inflação não soma ao rendimento: tira poder de compra.", "Inflation doesn't add to the return: it takes purchasing power away.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Para aquecer: seu salário subiu **5%** e a inflação do ano foi **5%**. Quanto mudou seu poder de compra, em %?", "Warm-up: your salary rose **5%** and inflation for the year was **5%**. How much did your purchasing power change, in %?")],
            "resposta": num(0, 0.01, [(5, 0.01, "5% foi o aumento em reais. Mas os preços subiram o mesmo.", "5% was the rise in reais. But prices rose just as much."),
                                      (10, 0.01, "Inflação não se soma ao aumento: ela tira poder de compra.", "Inflation doesn't add to the raise: it takes purchasing power away.")], casas=2, unidade=("%", "%")),
            "pistas": [P("O salário compra mais ou menos coisas que antes?", "Does the salary buy more or fewer things than before?"),
                       P("1,05 ÷ 1,05 = ?", "1.05 ÷ 1.05 = ?"),
                       P("Exemplo resolvido: 1,05 ÷ 1,05 − 1 = 0%. Ganhou mais reais, mas compra a mesma cesta.", "Worked example: 1.05 ÷ 1.05 − 1 = 0%. More reais, but it buys the same basket.")],
            "regra": P("Ganho real compara o crescimento do dinheiro com o crescimento dos preços.", "A real gain compares money's growth with prices' growth."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Juro real é fácil: **nominal menos inflação**. 10% − 4% = 6%. Pronto!", "The real rate is easy: **nominal minus inflation**. 10% − 4% = 6%. Done!")],
            "previsao": {"pergunta": P("Com juros de **10%** e inflação de **4%**, o ganho real exato é…", "With **10%** interest and **4%** inflation, the exact real gain is…"),
                         "opcoes": [P("Exatamente 6%", "Exactly 6%"), P("Um pouco menos que 6%", "A bit less than 6%"), P("Mais que 6%", "More than 6%")], "certa": 1,
                         "explica": P("1,10 ÷ 1,04 − 1 = 5,77%. O atalho exagera um pouco, e o exagero cresce quando as taxas são altas.", "1.10 ÷ 1.04 − 1 = 5.77%. The shortcut overstates a little, and the overstatement grows when rates are high.")},
            "bancada": {"tipo": "taxas", "modo": "real", "titulo": P("Nominal, inflação e real", "Nominal, inflation and real"),
                        "instrucao": P("Ache um cenário em que o atalho do Tino erre por **mais de 2 pontos percentuais**.", "Find a scenario where Tino's shortcut is off by **more than 2 percentage points**."),
                        "nominal": 10, "inflacao": 4, "nominalMax": 40, "inflacaoMax": 30, "passo": 0.5, "meta": {"gap": 2}},
            "esperarMeta": True,
            "resposta": num(REAL_10_4, 0.01, [(6, 0.005, "Esse é o atalho. Faça a divisão: 1,10 ÷ 1,04.", "That's the shortcut. Do the division: 1.10 ÷ 1.04.")],
                            casas=2, unidade=("%", "%"), pergunta=("Agora calcule o juro real exato para 10% nominais e 4% de inflação, em % (duas casas).", "Now calculate the exact real rate for 10% nominal and 4% inflation, in % (two decimals).")),
            "pistas": [P("Suba as duas taxas ao mesmo tempo e veja a diferença crescer.", "Raise both rates together and watch the gap grow."),
                       P("Com 40% de juros e 30% de inflação, o atalho diz 10%. Quanto dá a conta certa?", "With 40% interest and 30% inflation, the shortcut says 10%. What does the right calculation give?"),
                       P("Exemplo resolvido: 1,40 ÷ 1,30 − 1 = 7,69%, longe dos 10% do atalho. E 1,10 ÷ 1,04 − 1 = 5,77%.", "Worked example: 1.40 ÷ 1.30 − 1 = 7.69%, far from the shortcut's 10%. And 1.10 ÷ 1.04 − 1 = 5.77%.")],
            "regra": P("Juro real = (1 + nominal) ÷ (1 + inflação) − 1. O atalho da subtração só serve com taxas baixas, e mesmo assim exagera.", "Real rate = (1 + nominal) ÷ (1 + inflation) − 1. The subtraction shortcut only works with low rates, and even then overstates."),
        },
        {
            "quem": "vera",
            "pergunta": [P("O Tino projetou os fluxos de caixa **a preços de hoje** (sem inflação) e descontou a **12% nominais**. O que acontece com o VPL?",
                           "Tino projected the cash flows **at today's prices** (no inflation) and discounted at **12% nominal**. What happens to the NPV?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Fica alto demais", "It comes out too high", False, "É o contrário: a taxa tem inflação e os fluxos não, então o desconto pesa demais.", "It's the opposite: the rate has inflation and the flows don't, so the discount weighs too much."),
                op("Fica baixo demais: a taxa tem inflação e os fluxos não", "It comes out too low: the rate has inflation and the flows don't", True,
                   "Isso. Ou inflaciona os fluxos e usa a taxa nominal, ou mantém preços de hoje e usa a taxa real.", "Right. Either inflate the flows and use the nominal rate, or keep today's prices and use the real rate."),
                op("Não muda nada", "It doesn't change anything", False, "Misturar bases distorce o VPL.", "Mixing bases distorts the NPV.")]},
            "pistas": [P("A taxa de 12% inclui uma expectativa de inflação?", "Does the 12% rate include an inflation expectation?"),
                       P("Se os fluxos não crescem com a inflação, mas o desconto cresce, o VPL vai para que lado?", "If the flows don't grow with inflation but the discount does, which way does NPV go?"),
                       P("Exemplo resolvido: fluxos reais descontados a taxa nominal são descontados duas vezes pela inflação que não receberam. O VPL sai subestimado.", "Worked example: real flows discounted at a nominal rate get discounted for inflation they never received. NPV comes out understated.")],
            "regra": P("Fluxo nominal com taxa nominal; fluxo real (preços constantes) com taxa real. Nunca misture.", "Nominal flows with a nominal rate; real flows (constant prices) with a real rate. Never mix."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso novo: um contrato paga **6% ao ano** nominais, e a inflação esperada é **7%**. Qual o juro real, em % (duas casas)?", "New case: a contract pays **6% a year** nominal, and expected inflation is **7%**. What's the real rate, in % (two decimals)?")],
        "resposta": num(REAL_6_7, 0.01, [(-1, 0.005, "Esse é o atalho. Pela divisão, a perda é um pouco menor.", "That's the shortcut. With the division, the loss is a bit smaller."),
                                         (0.93, 0.01, "O sinal importa: com inflação acima do juro, o real é negativo.", "The sign matters: with inflation above the rate, the real rate is negative.")], casas=2, unidade=("%", "%")),
        "pistas": [P("Inflação maior que o juro: o resultado será negativo.", "Inflation above the rate: the result will be negative."),
                   P("1,06 ÷ 1,07 − 1.", "1.06 ÷ 1.07 − 1."),
                   P("Exemplo resolvido: 1,06 ÷ 1,07 = 0,99065 → −0,93% reais. O dinheiro cresce em reais, mas compra menos.", "Worked example: 1.06 ÷ 1.07 = 0.99065 → −0.93% real. The money grows in reais, but buys less.")],
        "regra": P("Juro real pode ser negativo: quando a inflação passa do juro, o poder de compra encolhe.", "The real rate can be negative: when inflation exceeds the rate, purchasing power shrinks."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Um modelo traz todos os fluxos a preços de hoje. Que taxa usar para descontar?", "A model has all flows at today's prices. Which rate should discount them?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("A taxa real", "The real rate", True, "Isso: preços constantes pedem taxa real.", "Right: constant prices call for a real rate."),
                     op("A taxa nominal", "The nominal rate", False, "A nominal tem inflação embutida; os fluxos não têm.", "The nominal rate has inflation built in; the flows don't.")]}}],
    "diario": P("Juro real = (1 + nominal) ÷ (1 + inflação) − 1, não a subtração. Pode ser negativo. Fluxo nominal com taxa nominal; fluxo a preços constantes com taxa real.",
                "Real rate = (1 + nominal) ÷ (1 + inflation) − 1, not the subtraction. It can be negative. Nominal flows with a nominal rate; flows at constant prices with a real rate."),
}

# ---------------------------------------------------------------------------------------------------
ANUAL_1 = (1.01 ** 12 - 1) * 100
ANUAL_10 = (1.10 ** 12 - 1) * 100
MENSAL_12 = (1.12 ** (1 / 12) - 1) * 100
assert round(ANUAL_1, 2) == 12.68 and round(ANUAL_10, 1) == 213.8 and round(MENSAL_12, 3) == 0.949
equivalente = {
    "id": "mensal-anual-e-cambio", "mundo": "04", "quem": "fox",
    "titulo": P("Mensal, anual e câmbio", "Monthly, annual and exchange rates"),
    "seo": {"slug": "taxa-equivalente-mensal-anual-e-cambio",
            "titulo": P("Taxa equivalente mensal e anual: aula grátis", "Monthly and annual equivalent rates: free lesson"),
            "descricao": P("Aprenda a converter taxa mensal em anual pela taxa equivalente, por que multiplicar por 12 erra e por que só converter a moeda não basta.",
                           "Learn to convert a monthly rate into an annual one with the equivalent rate, why multiplying by 12 is wrong and why converting currency isn't enough.")},
    "abertura": P("O modelo da Praça Aurora vai virar mensal, e o financiamento está em taxa anual. Ao mesmo tempo, a empresa quer avaliar um ponto nos Estados Unidos. A Fox sorri: “Dois jeitos de misturar unidades, um só cuidado”.",
                  "Praça Aurora's model is going monthly, and the loan is quoted at an annual rate. At the same time, the company wants to appraise a site in the United States. Fox smiles: “Two ways to mix units, one single care”."),
    "licao": {
        "ideia": [P("Taxa sempre vem com período. Para trocar o período, **componha**: anual = (1 + mensal)¹² − 1, e mensal = (1 + anual)^(1/12) − 1. Multiplicar ou dividir por 12 ignora os juros sobre juros.",
                    "A rate always comes with a period. To change the period, **compound**: annual = (1 + monthly)¹² − 1, and monthly = (1 + annual)^(1/12) − 1. Multiplying or dividing by 12 ignores interest on interest."),
                  P("Com moedas, vale o mesmo espírito: um fluxo em dólar se desconta com uma taxa **em dólar**. Converter pelo câmbio só troca a unidade; não traz a inflação, os juros e os impostos do outro mercado.",
                    "With currencies, the same spirit applies: a dollar cash flow is discounted at a **dollar** rate. Converting at the exchange rate only swaps the unit; it doesn't bring in the other market's inflation, rates and taxes.")],
        "termos": [
            termo("Taxa equivalente", "Equivalent rate", "Taxas de períodos diferentes que levam ao mesmo resultado no mesmo prazo.", "Rates for different periods that give the same result over the same term.",
                  "1% ao mês e 12,68% ao ano fazem R$ 100 virarem o mesmo em um ano.", "1% a month and 12.68% a year turn R$ 100 into the same amount in a year.",
                  "A taxa anual do financiamento vira taxa mensal no modelo de 60 meses.", "The loan's annual rate becomes a monthly rate in the 60-month model."),
            termo("Capitalização", "Compounding period", "De quanto em quanto tempo os juros são somados ao saldo.", "How often interest is added to the balance.",
                  "Juros do cartão: todo mês.", "Credit card interest: every month.",
                  "Modelo mensal pede taxa mensal equivalente.", "A monthly model needs an equivalent monthly rate."),
            termo("Taxa de câmbio", "Exchange rate", "Quantas unidades de uma moeda compram uma unidade de outra, numa data.", "How many units of one currency buy one unit of another, on a date.",
                  "R$ 5,00 por dólar, na cotação do dia.", "R$ 5.00 per dollar, at the day's quote.",
                  "Cada caso do Instituto declara a cotação e a data-base.", "Each Institute case states its quote and base date."),
            termo("Moeda do fluxo", "Cash flow currency", "A moeda em que o dinheiro entra e sai. A taxa de desconto precisa estar nela.", "The currency the money comes in and goes out in. The discount rate must be in it too.",
                  "Aluguel em dólar se compara com juros em dólar.", "Rent in dollars compares with interest in dollars.",
                  "Um ponto nos EUA tem fluxos em USD e taxa em USD.", "A US site has flows in USD and a rate in USD."),
        ],
        "exemplo": {
            "contexto": P("Uma conta rende **1% ao mês**. Quanto rende em **um ano**?", "An account earns **1% a month**. How much does it earn in **a year**?"),
            "passos": [P("Atalho errado: 1% × 12 = 12%.", "Wrong shortcut: 1% × 12 = 12%."),
                       P("Certo: 1,01¹² = 1,1268 → **12,68% ao ano**. Os 0,68 a mais são juros sobre juros.", "Right: 1.01¹² = 1.1268 → **12.68% a year**. The extra 0.68 is interest on interest."),
                       P("Caminho de volta: 12% ao ano → 1,12^(1/12) − 1 = **0,949% ao mês**, não 1%.", "The way back: 12% a year → 1.12^(1/12) − 1 = **0.949% a month**, not 1%.")],
            "conclusao": P("Com taxas pequenas a diferença parece pouca; num modelo de 60 meses, ela se acumula. Com taxas altas, o ×12 erra feio.", "With small rates the gap looks minor; in a 60-month model, it adds up. With high rates, × 12 is badly wrong."),
        },
        "confira": {
            "pergunta": P("**2% ao mês** dão quanto **ao ano**, juros compostos?", "**2% a month** gives how much **a year**, compound?"),
            "opcoes": [op("24%", "24%", False, "Isso é 2 × 12, sem juros sobre juros.", "That's 2 × 12, without interest on interest."),
                       op("26,82%", "26.82%", True, "Isso: 1,02¹² − 1 = 26,82%.", "Right: 1.02¹² − 1 = 26.82%."),
                       op("2%", "2%", False, "2% é a taxa de um mês.", "2% is one month's rate.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Para aquecer: **1% ao mês** equivale a quantos **% ao ano** (duas casas)?", "Warm-up: **1% a month** is equivalent to how many **% a year** (two decimals)?")],
            "resposta": num(ANUAL_1, 0.01, [(12, 0.005, "Isso é 1 × 12. Componha: 1,01 elevado a 12.", "That's 1 × 12. Compound: 1.01 to the power of 12.")], casas=2, unidade=("% ao ano", "% a year")),
            "pistas": [P("Um ano tem 12 meses compostos.", "A year has 12 compounded months."),
                       P("Calcule 1,01¹² e tire 1.", "Calculate 1.01¹² and subtract 1."),
                       P("Exemplo resolvido: 1,01¹² ≈ 1,126825 → 12,68% ao ano.", "Worked example: 1.01¹² ≈ 1.126825 → 12.68% a year.")],
            "regra": P("Anual = (1 + mensal)¹² − 1. Nunca mensal × 12.", "Annual = (1 + monthly)¹² − 1. Never monthly × 12."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Um cartão cobra **10% ao mês**. Ao ano, dá 120%, certo?", "A credit card charges **10% a month**. That's 120% a year, right?")],
            "previsao": {"pergunta": P("**10% ao mês**, compostos, dão ao ano…", "**10% a month**, compounded, gives per year…"),
                         "opcoes": [P("120%", "120%"), P("Um pouco mais que 120%", "A bit more than 120%"), P("Mais de 200%", "More than 200%")], "certa": 2,
                         "explica": P("1,10¹² − 1 = 213,8% ao ano. Com taxa alta, os juros sobre juros dominam.", "1.10¹² − 1 = 213.8% a year. With a high rate, interest on interest dominates.")},
            "bancada": {"tipo": "taxas", "modo": "equivalente", "titulo": P("Mensal × 12 contra composto", "Monthly × 12 against compound"),
                        "instrucao": P("Ache a taxa mensal em que o atalho “× 12” erra por **mais de 20 pontos percentuais** ao ano.", "Find the monthly rate where the “× 12” shortcut is off by **more than 20 percentage points** a year."),
                        "mensal": 1, "mensalMax": 15, "passo": 0.1, "meta": {"gap": 20}},
            "esperarMeta": True,
            "resposta": num(ANUAL_10, 0.1, [(120, 0.05, "Esse é o atalho × 12. Componha: 1,10¹².", "That's the × 12 shortcut. Compound: 1.10¹².")],
                            casas=1, unidade=("% ao ano", "% a year"), pergunta=("Qual a taxa anual equivalente a 10% ao mês, em % (uma casa)?", "What annual rate is equivalent to 10% a month, in % (one decimal)?")),
            "pistas": [P("Suba a taxa mensal e veja as duas barras se afastarem.", "Raise the monthly rate and watch the two bars pull apart."),
                       P("Por volta de 5% ao mês, a diferença passa de 20 pontos.", "Around 5% a month, the gap goes past 20 points."),
                       P("Exemplo resolvido: a 5,2% ao mês, ×12 dá 62,4% e o composto, 83,7%. E 1,10¹² − 1 = 213,8% ao ano.", "Worked example: at 5.2% a month, × 12 gives 62.4% and compound 83.7%. And 1.10¹² − 1 = 213.8% a year.")],
            "regra": P("Quanto maior a taxa, mais o “× 12” subestima. Converta sempre por taxa equivalente.", "The higher the rate, the more “× 12” understates. Always convert with the equivalent rate."),
        },
        {
            "quem": "vera",
            "pergunta": [P("O financiamento da Praça Aurora cobra **12% ao ano**. Para o modelo mensal de 60 meses, qual a taxa **ao mês** (três casas)?", "Praça Aurora's loan charges **12% a year**. For the 60-month monthly model, what's the rate **per month** (three decimals)?")],
            "resposta": num(MENSAL_12, 0.001, [(1, 0.0005, "12 ÷ 12 = 1% ao mês daria 12,68% ao ano, mais que o contrato. Use a raiz 12.", "12 ÷ 12 = 1% a month would give 12.68% a year, more than the contract. Use the 12th root.")], casas=3, unidade=("% ao mês", "% a month")),
            "pistas": [P("O caminho é o inverso: em vez de elevar a 12, eleve a 1/12.", "It's the reverse path: instead of raising to 12, raise to 1/12."),
                       P("1,12^(1/12) − 1.", "1.12^(1/12) − 1."),
                       P("Exemplo resolvido: 1,12^(1/12) ≈ 1,009489 → 0,949% ao mês.", "Worked example: 1.12^(1/12) ≈ 1.009489 → 0.949% a month.")],
            "regra": P("Mensal = (1 + anual)^(1/12) − 1. Dividir por 12 exagera a taxa mensal.", "Monthly = (1 + annual)^(1/12) − 1. Dividing by 12 overstates the monthly rate."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso novo: a Praça Aurora quer avaliar um ponto nos **EUA**: **US$ 60 mil** de investimento e **US$ 17 mil por ano**, por 4 anos. O Tino converteu tudo para reais a **R$ 5 por dólar** e descontou a **12%**, a taxa em reais do caso brasileiro.",
                       "New case: Praça Aurora wants to appraise a site in the **US**: **US$ 60k** invested and **US$ 17k a year** for 4 years. Tino converted everything to reais at **R$ 5 per dollar** and discounted at **12%**, the Brazilian case's reais rate.")],
        "resposta": {"tipo": "escolha", "pergunta": P("O que está errado?", "What's wrong?"), "opcoes": [
            op("Nada: com o câmbio, os números ficam comparáveis", "Nothing: with the exchange rate, the numbers become comparable", False,
               "Câmbio troca a unidade, mas não traz a inflação, os juros e os impostos americanos.", "The exchange rate swaps the unit, but doesn't bring in US inflation, rates and taxes."),
            op("A taxa precisa estar na moeda do fluxo (dólar) e as premissas devem ser do mercado americano; converter para reais, só no fim, se precisar", "The rate must be in the cash flow's currency (dollars) and the assumptions must be the US market's; convert to reais only at the end, if needed", True,
               "Isso. Converter pelo câmbio de hoje não “localiza” o modelo: o mercado americano tem outra inflação, outros juros e outros impostos.", "Right. Converting at today's exchange rate doesn't “localise” the model: the US market has different inflation, rates and taxes."),
            op("Devia usar R$ 5,50 por dólar para ser conservador", "He should use R$ 5.50 per dollar to be conservative", False,
               "Mudar a cotação não resolve a mistura de taxa em reais com fluxo em dólar.", "Changing the quote doesn't fix mixing a reais rate with a dollar cash flow.")]},
        "pistas": [P("A taxa de 12% foi pensada para que moeda e que mercado?", "Which currency and market was the 12% rate designed for?"),
                   P("Se a inflação nos EUA é diferente da do Brasil, a taxa nominal em dólar também é.", "If US inflation differs from Brazil's, the nominal dollar rate does too."),
                   P("Exemplo resolvido: desconte os US$ com uma taxa em US$ e premissas americanas (inflação, imposto, juros). Converta para reais no fim, se o comitê pedir, declarando a cotação e a data.", "Worked example: discount the US$ at a US$ rate with US assumptions (inflation, tax, rates). Convert to reais at the end, if the committee asks, stating the quote and date.")],
        "regra": P("Taxa na moeda do fluxo. Converter pelo câmbio troca a unidade, mas não localiza um modelo: cada mercado tem suas premissas.", "The rate in the cash flow's currency. Converting at the exchange rate swaps the unit but doesn't localise a model: each market has its own assumptions."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Um modelo é mensal e a taxa exigida é anual. O que fazer?", "A model is monthly and the required rate is annual. What do you do?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Converter pela taxa equivalente: (1 + anual)^(1/12) − 1", "Convert with the equivalent rate: (1 + annual)^(1/12) − 1", True, "Isso: taxa e fluxo no mesmo período.", "Right: rate and flow in the same period."),
                     op("Dividir a taxa anual por 12", "Divide the annual rate by 12", False, "Isso exagera a taxa mensal.", "That overstates the monthly rate.")]}}],
    "diario": P("Taxa sempre com período. Anual = (1 + mensal)¹² − 1; mensal = (1 + anual)^(1/12) − 1; nunca × 12 ou ÷ 12. Taxa na moeda do fluxo: converter pelo câmbio troca a unidade, mas não localiza o modelo.",
                "A rate always with its period. Annual = (1 + monthly)¹² − 1; monthly = (1 + annual)^(1/12) − 1; never × 12 or ÷ 12. The rate in the cash flow's currency: converting at the exchange rate swaps the unit but doesn't localise the model."),
}

MUNDOS = [
    {"numero": "01", "nome": "Foundations", "tema": P("Pergunta, premissas, horizonte e unidades", "Question, assumptions, horizon and units"),
     "resumo": P("Separar entradas, cálculos e saídas, e não misturar unidades nem períodos.", "Separate inputs, calculations and outputs, and don't mix units or periods."),
     "missoes": ["a-pergunta-do-modelo", "unidades-que-nao-se-misturam"]},
    {"numero": "02", "nome": "Sheets", "tema": P("Fórmulas, referências e checagens", "Formulas, references and checks"),
     "resumo": P("Construir uma planilha auditável, que se explica e avisa quando algo não fecha.", "Build an auditable spreadsheet that explains itself and warns you when something doesn't add up."),
     "missoes": ["a-planilha-que-se-explica", "checagens-que-avisam"]},
    {"numero": "03", "nome": "Time Value", "tema": P("Juros compostos, valor presente, VPL e TIR", "Compound interest, present value, NPV and IRR"),
     "resumo": P("Comparar fluxos em datas diferentes trazendo tudo para hoje.", "Compare cash flows on different dates by bringing them all to today."),
     "missoes": ["um-real-hoje-vale-mais", "trazendo-o-futuro-para-hoje"]},
    {"numero": "04", "nome": "Economy", "tema": P("Inflação, juros reais, taxas equivalentes e câmbio", "Inflation, real rates, equivalent rates and exchange rates"),
     "resumo": P("Converter premissas sem misturar nominal com real, mês com ano ou real com dólar.", "Convert assumptions without mixing nominal with real, month with year or reais with dollars."),
     "missoes": ["juros-reais-e-nominais", "mensal-anual-e-cambio"]},
]
MISSOES = [pergunta, unidades, planilha, checagens, juros, vpl_licao, inflacao, equivalente]


# Os 20 mundos do GDD, para o mapa do jogo mostrar a jornada inteira (05 a 20 aparecem travados, "em breve").
# Vêm da mesma fonte da ementa (ferramentas/conteudo.py).
sys.path.insert(0, str(RAIZ / "ferramentas"))
from conteudo import ATOS as _ATOS  # noqa: E402

ATOS = [{"no": P(*a["no"]), "nome": a["nome"], "sub": P(*a["sub"]),
         "mundos": [m[0] for m in a["mundos"]]} for a in _ATOS]
FUTUROS = [{"numero": m[0], "nome": m[1], "tema": P(*m[2])}
           for a in _ATOS for m in a["mundos"] if m[0] not in {x["numero"] for x in MUNDOS}]


def arquivos():
    out = {DEST / "mundos.json": {"versao": 1, "mundos": MUNDOS, "atos": ATOS, "futuros": FUTUROS}}
    for m in MISSOES:
        out[DEST / "missoes" / f"{m['id']}.json"] = m
    return {p: json.dumps(d, ensure_ascii=False, indent=1) + "\n" for p, d in out.items()}


def main():
    conferir = "--conferir" in sys.argv
    ruins = []
    # SEO (docs/seo-dos-jogos.md do hub): título com " · Fox.fin" até 60 caracteres, descrição até 155
    for m in MISSOES:
        seo = m["seo"]
        for lg in ("pt", "en"):
            if len(seo["titulo"][lg]) + len(" · Fox.fin") > 60:
                ruins.append(f"{m['id']}: título SEO ({lg}) passa de 60 caracteres")
            if len(seo["descricao"][lg]) > 155:
                ruins.append(f"{m['id']}: descrição SEO ({lg}) passa de 155 caracteres")
    for p, txt in arquivos().items():
        if conferir:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(str(p.relative_to(RAIZ)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    esquema = (RAIZ / "supabase" / "esquema.sql").read_text(encoding="utf-8")
    if f"'missoes', 'concluida', {len(MISSOES)})" not in esquema:
        ruins.append(f"supabase/esquema.sql (o mínimo do certificado deve ser {len(MISSOES)}, o número de missões)")
    if conferir:
        if ruins:
            print("Conteúdo desatualizado (rode python3 ferramentas/gerar_missoes.py):", *ruins, sep="\n  ")
            sys.exit(1)
        print("conteúdo do jogo em dia")
    else:
        print(f"{len(MISSOES)} missões gravadas em conteudo/")


if __name__ == "__main__":
    main()
