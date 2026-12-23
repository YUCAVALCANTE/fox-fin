"""Fox.fin · missões dos mundos 08 (Working Capital), 09 (Assets) e 10 (Funding).

Mesmo formato das missões de gerar_missoes.py. Empresas e números são fictícios, para ensinar.
"""
from base_missoes import P, op, termo, cel, num, cats

# ===================================================================================================
# MUNDO 08 · WORKING CAPITAL
# ===================================================================================================
# Distribuidora Rota Fresca: vendas 3,6 mi/ano, CMV 2,16 mi/ano, PMR 45, PME 30, PMP 20 (ano comercial de 360 dias)
def giro(vendas, cmv, pmr, pme, pmp):
    return vendas / 360 * pmr + cmv / 360 * pme - cmv / 360 * pmp


GIRO_ROTA = giro(3600000, 2160000, 45, 30, 20)
assert abs(GIRO_ROTA - 510000) < 1e-6
assert 390000 <= giro(3600000, 2160000, 45, 30, 39) <= 400000
assert giro(3600000, 2160000, 45, 30, 38) > 400000 and giro(3600000, 2160000, 45, 30, 40) >= 390000
CRESC_GIRO = giro(3600000 * 1.2, 2160000 * 1.2, 45, 30, 20) - GIRO_ROTA
assert abs(CRESC_GIRO - 102000) < 1e-6

ciclo = {
    "id": "o-ciclo-de-caixa", "mundo": "08", "quem": "fox",
    "titulo": P("O ciclo do caixa", "The cash cycle"),
    "seo": {"slug": "ciclo-de-caixa-pmr-pme-pmp",
            "titulo": P("Ciclo de caixa: PMR, PME e PMP", "Cash cycle: DSO, DIO and DPO"),
            "descricao": P("Aprenda a calcular o ciclo de caixa e a necessidade de capital de giro com prazos de clientes, estoque e fornecedores, e por que crescer consome caixa.",
                           "Learn to work out the cash cycle and working capital needs from customer, inventory and supplier days, and why growth consumes cash.")},
    "abertura": P("A Sala do Giro tem um relógio de parede com três ponteiros pintados à mão: estoque, clientes, fornecedores. A Fox dá corda: “O dinheiro de uma empresa passa um tempo preso antes de voltar. Medir esse tempo é medir quanto caixa a operação come”.",
                  "The Turnover Room has a wall clock with three hand-painted hands: inventory, customers, suppliers. Fox winds it up: “A company's money spends some time stuck before it comes back. Measuring that time is measuring how much cash the operation eats”."),
    "licao": {
        "ideia": [P("Uma distribuidora compra mercadoria, guarda no **estoque**, vende a prazo e só recebe depois. Enquanto isso, ela também deve aos **fornecedores**. O **capital de giro** é o dinheiro preso nesse caminho: **clientes + estoque − fornecedores**.",
                    "A distributor buys goods, holds them in **inventory**, sells on credit and only gets paid later. Meanwhile, it also owes its **suppliers**. **Working capital** is the money stuck along the way: **receivables + inventory − payables**."),
                  P("Em dias: **ciclo de caixa = dias de estoque + dias a receber − dias a pagar**. Quanto mais longo o ciclo, mais caixa a operação precisa, e esse caixa cresce junto com as vendas.",
                    "In days: **cash cycle = inventory days + receivable days − payable days**. The longer the cycle, the more cash the operation needs, and that cash grows with sales.")],
        "termos": [
            termo("PMR (dias a receber)", "DSO (days sales outstanding)", "Quantos dias, em média, os clientes levam para pagar.", "How many days, on average, customers take to pay.",
                  "A loja que vende no cartão e recebe em 30 dias.", "The shop that sells on card and gets paid in 30 days.",
                  "A Rota Fresca recebe dos mercados em 45 dias.", "Rota Fresca gets paid by supermarkets in 45 days."),
            termo("PME (dias de estoque)", "DIO (days inventory outstanding)", "Quantos dias a mercadoria fica parada antes de ser vendida.", "How many days goods sit before being sold.",
                  "As latas na despensa que você só abre no fim do mês.", "The tins in the pantry you only open at the end of the month.",
                  "30 dias de estoque na Rota Fresca.", "30 days of inventory at Rota Fresca."),
            termo("PMP (dias a pagar)", "DPO (days payables outstanding)", "Quantos dias a empresa leva para pagar os fornecedores.", "How many days the company takes to pay its suppliers.",
                  "A fatura do cartão de crédito, que você paga semanas depois da compra.", "The credit card bill, which you pay weeks after buying.",
                  "A Rota Fresca paga os produtores em 20 dias.", "Rota Fresca pays its producers in 20 days."),
            termo("Capital de giro", "Working capital", "Dinheiro preso na operação: clientes + estoque − fornecedores.", "Money tied up in operations: receivables + inventory − payables.",
                  "O troco e o estoque que a barraca precisa antes de abrir.", "The change and stock a stall needs before opening.",
                  "R$ 510 mil presos na operação da Rota Fresca.", "R$ 510k tied up in Rota Fresca's operations."),
        ],
        "exemplo": {
            "contexto": P("Uma loja de roupas vende **R$ 720 mil por ano** e o custo das mercadorias é **R$ 360 mil**. Ela recebe em **30 dias**, guarda estoque por **60 dias** e paga em **30 dias**.",
                          "A clothes shop sells **R$ 720k a year** and the cost of goods is **R$ 360k**. It gets paid in **30 days**, holds stock for **60 days** and pays in **30 days**."),
            "passos": [P("Clientes = 720.000 ÷ 360 × 30 = **R$ 60.000**.", "Receivables = 720,000 ÷ 360 × 30 = **R$ 60,000**."),
                       P("Estoque = 360.000 ÷ 360 × 60 = **R$ 60.000**; fornecedores = 360.000 ÷ 360 × 30 = **R$ 30.000**.", "Inventory = 360,000 ÷ 360 × 60 = **R$ 60,000**; payables = 360,000 ÷ 360 × 30 = **R$ 30,000**."),
                       P("Capital de giro = 60.000 + 60.000 − 30.000 = **R$ 90.000**. Ciclo = 60 + 30 − 30 = **60 dias**.", "Working capital = 60,000 + 60,000 − 30,000 = **R$ 90,000**. Cycle = 60 + 30 − 30 = **60 days**.")],
            "conclusao": P("Clientes se medem pelas vendas; estoque e fornecedores, pelo custo das mercadorias. Misturar as bases é um erro comum.", "Receivables are measured against sales; inventory and payables, against cost of goods. Mixing the bases is a common mistake."),
        },
        "confira": {
            "pergunta": P("Uma empresa passa a pagar os fornecedores em 40 dias, em vez de 20. O capital de giro…", "A company starts paying suppliers in 40 days instead of 20. Working capital…"),
            "opcoes": [op("Diminui: os fornecedores financiam mais tempo da operação", "Falls: suppliers fund more of the operation's time", True, "Isso: mais dias a pagar seguram o dinheiro mais tempo na empresa.", "Right: more payable days keep the money in the company longer."),
                       op("Aumenta: a dívida com os fornecedores fica no caixa por mais tempo", "Rises: the debt to suppliers weighs on cash for longer", False, "Pagar mais tarde segura o caixa: o giro diminui.", "Paying later holds on to cash: working capital falls."),
                       op("Não muda", "Doesn't change", False, "Fornecedores entram na conta com sinal de menos.", "Payables enter the calculation with a minus sign.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("A Rota Fresca guarda estoque por **30 dias**, recebe dos clientes em **45 dias** e paga os fornecedores em **20 dias**. Qual o **ciclo de caixa**, em dias?",
                           "Rota Fresca holds stock for **30 days**, gets paid by customers in **45 days** and pays suppliers in **20 days**. What is the **cash cycle**, in days?")],
            "resposta": num(55, 0.5, [(95, 0.5, "Os dias a pagar entram com sinal de menos: os fornecedores financiam parte do ciclo.", "Payable days go in with a minus sign: suppliers fund part of the cycle."),
                                      (35, 0.5, "Você tirou os dias a receber. Eles somam: o dinheiro demora a voltar.", "You subtracted receivable days. They add: the money takes time to come back.")], casas=0, unidade=("dias", "days")),
            "pistas": [P("O dinheiro sai quando você paga o fornecedor e volta quando o cliente paga.", "Money leaves when you pay the supplier and returns when the customer pays."),
                       P("Ciclo = estoque + receber − pagar.", "Cycle = inventory + receivable − payable."),
                       P("Exemplo resolvido: 30 + 45 − 20 = 55 dias.", "Worked example: 30 + 45 − 20 = 55 days.")],
            "regra": P("Ciclo de caixa = dias de estoque + dias a receber − dias a pagar.", "Cash cycle = inventory days + receivable days − payable days."),
        },
        {
            "quem": "tino",
            "pergunta": [P("O banco só empresta até **R$ 400 mil** de capital de giro para a Rota Fresca, e o giro está em R$ 510 mil. Vamos pedir para os clientes pagarem à vista?",
                           "The bank will only lend up to **R$ 400k** of working capital to Rota Fresca, and working capital is R$ 510k. Shall we ask customers to pay upfront?")],
            "previsao": {"pergunta": P("Sem mexer nos clientes, que alavanca baixa o capital de giro?", "Without touching customers, which lever lowers working capital?"),
                         "opcoes": [P("Pagar os fornecedores mais tarde", "Paying suppliers later"), P("Aumentar o estoque", "Increasing inventory"), P("Vender mais", "Selling more")], "certa": 0,
                         "explica": P("Mais dias a pagar seguram o dinheiro na empresa. Mais estoque ou mais vendas aumentam o dinheiro preso.",
                                      "More payable days keep money in the company. More inventory or more sales increase the money tied up.")},
            "bancada": {"tipo": "planilha", "titulo": P("Capital de giro da Rota Fresca", "Rota Fresca's working capital"),
                        "instrucao": P("Negocie **só os dias a pagar** até o capital de giro ficar entre R$ 390 mil e R$ 400 mil.", "Negotiate **only payable days** until working capital is between R$ 390k and R$ 400k."),
                        "celulas": [cel("B2", "Vendas do ano", "Sales for the year", 3600000), cel("B3", "Custo das mercadorias do ano", "Cost of goods for the year", 2160000),
                                    cel("B4", "Dias a receber (PMR)", "Receivable days (DSO)", 45, fmt="int"), cel("B5", "Dias de estoque (PME)", "Inventory days (DIO)", 30, fmt="int"),
                                    cel("B6", "Dias a pagar (PMP)", "Payable days (DPO)", 20, fmt="int"),
                                    cel("B7", "Clientes a receber", "Receivables", formula="=B2/360*B4"),
                                    cel("B8", "Estoque", "Inventory", formula="=B3/360*B5"),
                                    cel("B9", "Fornecedores a pagar", "Payables", formula="=B3/360*B6"),
                                    cel("B10", "Capital de giro", "Working capital", formula="=B7+B8-B9")],
                        "editaveis": ["B6"], "saida": "B10",
                        "meta": {"tipo": "alvo", "celula": "B10", "min": 390000, "max": 400000}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Uns 39 dias a pagar resolvem a conta. Qual o cuidado antes de levar isso ao comitê?", "About 39 payable days solve the sum. What's the caveat before taking it to the committee?"), "opcoes": [
                op("Confirmar que os fornecedores aceitam o prazo, sem cobrar mais caro por ele", "Confirm suppliers accept the terms, without charging more for them", True,
                   "Isso. Prazo maior pode vir com preço maior ou desconto perdido. É uma premissa a justificar, não um botão.", "Right. Longer terms may come with a higher price or a lost discount. It's an assumption to justify, not a button."),
                op("Nenhum: é só mudar o número na planilha", "None: just change the number in the spreadsheet", False, "Mudar a planilha não convence o fornecedor.", "Changing the spreadsheet doesn't convince the supplier."),
                op("Atrasar os pagamentos sem avisar: em 39 dias quase ninguém vai cobrar de verdade", "Pay late without telling anyone: within 39 days hardly any supplier will complain", False, "Atraso não é prazo negociado: gera multa e quebra a confiança.", "Late payment isn't negotiated terms: it brings penalties and breaks trust.")]},
            "pistas": [P("Cada dia a mais de prazo com fornecedor vale 2.160.000 ÷ 360 = R$ 6.000.", "Each extra day of supplier terms is worth 2,160,000 ÷ 360 = R$ 6,000."),
                       P("Faltam uns R$ 110 mil a R$ 120 mil para chegar à faixa.", "You need about R$ 110k to R$ 120k to reach the range."),
                       P("Exemplo resolvido: com 39 dias, fornecedores = 234.000 e o giro = 450.000 + 180.000 − 234.000 = R$ 396.000. Digite 39.", "Worked example: with 39 days, payables = 234,000 and working capital = 450,000 + 180,000 − 234,000 = R$ 396,000. Type 39.")],
            "regra": P("Clientes se calculam sobre as vendas; estoque e fornecedores, sobre o custo das mercadorias. Cada prazo é uma premissa negociada.", "Receivables are based on sales; inventory and payables, on cost of goods. Each term is a negotiated assumption."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Com os prazos originais (giro de R$ 510 mil), a Rota Fresca planeja **crescer 20%** em vendas e custos. Quanto **caixa a mais** fica preso no capital de giro?",
                           "With the original terms (R$ 510k of working capital), Rota Fresca plans to **grow 20%** in sales and costs. How much **extra cash** gets tied up in working capital?")],
            "resposta": num(CRESC_GIRO, 0.5, [(0, 0.5, "Os prazos não mudam, mas os valores em reais crescem com as vendas.", "The terms don't change, but the amounts in reais grow with sales."),
                                              (612000, 0.5, "Esse é o giro novo inteiro. A pergunta é quanto a mais.", "That's the whole new working capital. The question is how much extra.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Com os mesmos prazos, cada item do giro cresce na mesma proporção das vendas.", "With the same terms, each working-capital item grows in proportion to sales."),
                       P("Giro novo = 510.000 × 1,2.", "New working capital = 510,000 × 1.2."),
                       P("Exemplo resolvido: 612.000 − 510.000 = R$ 102.000 a mais presos na operação.", "Worked example: 612,000 − 510,000 = R$ 102,000 more tied up in operations.")],
            "regra": P("Crescer receita consome caixa: o capital de giro cresce junto com as vendas, antes do lucro virar dinheiro.", "Growing revenue consumes cash: working capital grows with sales, before profit turns into money."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: uma **operadora da Praça Aurora** recebe dos cartões em **30 dias**, guarda ingredientes por **5 dias** e paga os fornecedores em **25 dias**. Qual o **ciclo de caixa**?",
                       "Committee case: a **Praça Aurora operator** gets paid by card companies in **30 days**, holds ingredients for **5 days** and pays suppliers in **25 days**. What is the **cash cycle**?")],
        "resposta": num(10, 0.5, [(60, 0.5, "Os dias a pagar diminuem o ciclo.", "Payable days shorten the cycle."),
                                  (0, 0.5, "Confira: 5 + 30 − 25.", "Check: 5 + 30 − 25.")], casas=0, unidade=("dias", "days")),
        "pistas": [P("Mesma fórmula, negócio novo.", "Same formula, new business."),
                   P("Estoque + receber − pagar.", "Inventory + receivable − payable."),
                   P("Exemplo resolvido: 5 + 30 − 25 = 10 dias.", "Worked example: 5 + 30 − 25 = 10 days.")],
        "regra": P("Restaurantes têm pouco estoque, mas o prazo do cartão pesa. O ciclo depende do negócio, não de uma regra geral.", "Restaurants hold little stock, but card terms weigh. The cycle depends on the business, not a general rule."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Uma empresa vende cada vez mais, o lucro sobe, mas o caixa aperta. Qual a explicação mais provável?", "A company sells more and more, profit rises, but cash gets tight. What's the most likely explanation?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("O capital de giro cresce com as vendas e prende caixa", "Working capital grows with sales and ties up cash", True, "Isso: mais vendas a prazo e mais estoque antes do dinheiro voltar.", "Right: more credit sales and more stock before the money comes back."),
                     op("O lucro está errado: vendas maiores sempre trazem mais caixa", "Profit is wrong: higher sales always bring in more cash right away", False, "O lucro pode estar certo; o caixa segue outro ritmo.", "Profit can be right; cash follows a different pace.")]}}],
    "diario": P("Capital de giro = clientes + estoque − fornecedores; ciclo de caixa = dias de estoque + dias a receber − dias a pagar. Clientes sobre as vendas; estoque e fornecedores sobre o custo das mercadorias. Com os mesmos prazos, o giro cresce com as vendas: crescer consome caixa.",
                "Working capital = receivables + inventory − payables; cash cycle = inventory days + receivable days − payable days. Receivables on sales; inventory and payables on cost of goods. With the same terms, working capital grows with sales: growth consumes cash."),
}

# ---------------------------------------------------------------------------------------------------
CAIXA_OP = 40000 + 5000 - 15000 - (-2000) + 6000
assert CAIXA_OP == 38000

giro_mensal = {
    "id": "o-giro-no-fluxo-de-caixa", "mundo": "08", "quem": "vera",
    "titulo": P("O giro no fluxo de caixa", "Working capital in the cash flow"),
    "seo": {"slug": "capital-de-giro-no-fluxo-de-caixa",
            "titulo": P("Capital de giro no fluxo de caixa", "Working capital in the cash flow"),
            "descricao": P("Aprenda a levar a variação do capital de giro para o fluxo de caixa operacional: quando aumento de clientes e estoque tira caixa e fornecedor devolve.",
                           "Learn to carry the change in working capital into operating cash flow: when more receivables and stock take cash and payables give it back.")},
    "abertura": P("A Vera espalha três extratos sobre a mesa da Sala do Giro: “O giro de janeiro e o de fevereiro não interessam sozinhos. O que mexe no caixa é a diferença entre eles. E o sinal dessa diferença derruba muito analista bom”.",
                  "Vera spreads three statements on the Turnover Room's table: “January's and February's working capital don't matter on their own. What moves cash is the difference between them. And the sign of that difference trips up many good analysts”."),
    "licao": {
        "ideia": [P("Num modelo mensal, o fluxo de caixa da operação parte do lucro e corrige o que não é dinheiro: **soma a depreciação** (não sai do caixa) e **tira o aumento do capital de giro**.",
                    "In a monthly model, operating cash flow starts from profit and corrects what isn't money: it **adds back depreciation** (it doesn't leave cash) and **subtracts the increase in working capital**."),
                  P("A regra dos sinais: **ativo que sobe tira caixa** (mais clientes a receber, mais estoque); **passivo que sobe dá caixa** (mais fornecedores a pagar). Quando caem, o sinal se inverte.",
                    "The sign rule: **an asset that rises takes cash** (more receivables, more inventory); **a liability that rises gives cash** (more payables). When they fall, the sign flips.")],
        "termos": [
            termo("Variação do capital de giro", "Change in working capital", "Giro do fim do mês menos giro do começo. Aumento consome caixa.", "Month-end working capital minus month-start. An increase consumes cash.",
                  "Comprar mais mantimentos para a despensa: a despensa enche, a carteira esvazia.", "Buying more groceries for the pantry: the pantry fills, the wallet empties.",
                  "Clientes foram de 80 mil para 95 mil: −15 mil no caixa.", "Receivables went from 80k to 95k: −15k in cash."),
            termo("Fluxo de caixa operacional", "Operating cash flow", "Dinheiro gerado pela operação: lucro + depreciação − aumento do giro.", "Money generated by operations: profit + depreciation − increase in working capital.",
                  "O que sobra do salário depois das contas do mês, de verdade.", "What's really left of your salary after the month's bills.",
                  "40 + 5 − 15 + 2 + 6 = R$ 38 mil.", "40 + 5 − 15 + 2 + 6 = R$ 38k."),
            termo("Depreciação", "Depreciation", "A parte do custo de um ativo que vai para a DRE a cada período. Não é saída de caixa.", "The part of an asset's cost that goes to the income statement each period. It isn't a cash outflow.",
                  "O carro que perde valor todo ano sem você pagar nada por isso.", "The car that loses value every year without you paying anything for it.",
                  "R$ 5 mil de depreciação por mês dos fornos.", "R$ 5k of monthly depreciation on the ovens."),
        ],
        "exemplo": {
            "contexto": P("Num mês, a empresa lucrou **R$ 20 mil**, teve **R$ 3 mil de depreciação**, o **estoque subiu R$ 4 mil** e os **fornecedores subiram R$ 1 mil**.", "In a month, the company made **R$ 20k profit**, had **R$ 3k depreciation**, **inventory rose R$ 4k** and **payables rose R$ 1k**."),
            "passos": [P("Comece do lucro: **20.000**. Some a depreciação: **+3.000**.", "Start from profit: **20,000**. Add depreciation: **+3,000**."),
                       P("Estoque é ativo e subiu: **−4.000**. Fornecedores é passivo e subiu: **+1.000**.", "Inventory is an asset and rose: **−4,000**. Payables is a liability and rose: **+1,000**."),
                       P("Caixa da operação = 20.000 + 3.000 − 4.000 + 1.000 = **R$ 20.000**.", "Operating cash = 20,000 + 3,000 − 4,000 + 1,000 = **R$ 20,000**.")],
            "conclusao": P("Lucro e caixa operacional deram iguais por coincidência: o que a depreciação devolveu, o giro levou.", "Profit and operating cash came out equal by coincidence: what depreciation gave back, working capital took."),
        },
        "confira": {
            "pergunta": P("O estoque caiu R$ 10 mil no mês. No fluxo de caixa, isso…", "Inventory fell R$ 10k in the month. In the cash flow, that…"),
            "opcoes": [op("Soma R$ 10 mil: a empresa vendeu estoque sem repor", "Adds R$ 10k: the company sold stock without replacing it", True, "Isso: ativo que cai libera caixa.", "Right: an asset that falls releases cash."),
                       op("Tira R$ 10 mil", "Takes R$ 10k", False, "Tira quando o estoque sobe. Aqui caiu.", "It takes when inventory rises. Here it fell."),
                       op("Não muda o caixa", "Doesn't change cash", False, "Estoque é dinheiro parado: quando diminui, o dinheiro volta.", "Inventory is idle money: when it shrinks, the money comes back.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("Os clientes a receber da Rota Fresca foram de **R$ 80 mil** em janeiro para **R$ 95 mil** em fevereiro. Qual o **efeito no caixa** de fevereiro? (Use sinal: negativo se tira caixa.)",
                           "Rota Fresca's receivables went from **R$ 80k** in January to **R$ 95k** in February. What is the **effect on February cash**? (Use a sign: negative if it takes cash.)")],
            "resposta": num(-15000, 0.5, [(15000, 0.5, "O valor está certo, mas o sinal não: clientes a receber subiram, então o dinheiro ficou com eles.", "The amount is right, but the sign isn't: receivables rose, so the money stayed with the customers."),
                                          (-95000, 0.5, "O caixa sente só a variação, não o saldo inteiro.", "Cash only feels the change, not the whole balance.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Quanto os clientes a receber aumentaram?", "How much did receivables increase?"),
                       P("Ativo que sobe tira caixa: sinal negativo.", "An asset that rises takes cash: negative sign."),
                       P("Exemplo resolvido: 95.000 − 80.000 = 15.000 a mais com os clientes; efeito no caixa = −15.000.", "Worked example: 95,000 − 80,000 = 15,000 more with customers; cash effect = −15,000.")],
            "regra": P("Ativo de giro que sobe tira caixa; passivo de giro que sobe dá caixa.", "A working-capital asset that rises takes cash; a working-capital liability that rises gives cash."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Montei o caixa operacional de fevereiro: deu **R$ 68 mil**, bem mais que o lucro de R$ 40 mil! Os clientes compraram muito.",
                           "I built February's operating cash: it came to **R$ 68k**, well above the R$ 40k profit! Customers bought a lot.")],
            "previsao": {"pergunta": P("Clientes subiram R$ 15 mil. O caixa operacional deve ficar acima ou abaixo do lucro + depreciação (R$ 45 mil) por causa disso?", "Receivables rose R$ 15k. Should operating cash end up above or below profit + depreciation (R$ 45k) because of that?"),
                         "opcoes": [P("Acima", "Above"), P("Abaixo", "Below"), P("Igual", "Equal")], "certa": 1,
                         "explica": P("Clientes a receber são ativo: quando sobem, o dinheiro ficou com eles. O efeito puxa o caixa para baixo; o Tino somou com o sinal trocado.",
                                      "Receivables are an asset: when they rise, the money stayed with customers. The effect pulls cash down; Tino added it with the wrong sign.")},
            "bancada": {"tipo": "planilha", "titulo": P("Caixa operacional de fevereiro (modelo do Tino)", "February operating cash (Tino's model)"),
                        "instrucao": P("Selecione a célula com o sinal errado e confirme.", "Select the cell with the wrong sign and confirm."),
                        "mostrarFormulas": True,
                        "celulas": [cel("B2", "Lucro do mês", "Profit for the month", 40000), cel("B3", "Depreciação", "Depreciation", 5000),
                                    cel("B4", "Aumento de clientes a receber", "Increase in receivables", 15000),
                                    cel("B5", "Aumento de estoque", "Increase in inventory", -2000),
                                    cel("B6", "Aumento de fornecedores a pagar", "Increase in payables", 6000),
                                    cel("B7", "Efeito dos clientes no caixa", "Receivables effect on cash", formula="=B4"),
                                    cel("B8", "Efeito do estoque no caixa", "Inventory effect on cash", formula="=-B5"),
                                    cel("B9", "Efeito dos fornecedores no caixa", "Payables effect on cash", formula="=B6"),
                                    cel("B10", "Caixa operacional", "Operating cash", formula="=B2+B3+SUM(B7:B9)")],
                        "meta": {"tipo": "clicar", "certa": "B7", "fbs": {
                            "B8": P("O estoque caiu (aumento negativo); com o menos na frente, vira +2.000. Está certo.", "Inventory fell (negative increase); with the minus in front it becomes +2,000. That's right."),
                            "B9": P("Fornecedores é passivo: quando sobe, dá caixa. Sinal positivo está certo.", "Payables is a liability: when it rises, it gives cash. A positive sign is right."),
                            "B10": P("A soma está certa. O problema vem de uma das parcelas.", "The sum is right. The problem comes from one of its parts.")}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Para cada efeito, pergunte: é ativo ou passivo? Subiu ou caiu?", "For each effect, ask: is it an asset or liability? Did it rise or fall?"),
                       P("Clientes a receber é ativo e subiu. O efeito no caixa devia ser negativo.", "Receivables is an asset and rose. Its cash effect should be negative."),
                       P("Exemplo resolvido: B7 devia ser =−B4. As outras células estão certas.", "Worked example: B7 should be =−B4. The other cells are right.")],
            "concluir": P("Com o sinal certo, o caixa operacional é 40 + 5 − 15 + 2 + 6 = R$ 38 mil, não R$ 68 mil.", "With the right sign, operating cash is 40 + 5 − 15 + 2 + 6 = R$ 38k, not R$ 68k."),
            "regra": P("No fluxo de caixa, todo ativo de giro entra com sinal de menos (−aumento) e todo passivo de giro com sinal de mais.", "In the cash flow, every working-capital asset goes in with a minus sign (−increase) and every working-capital liability with a plus."),
        },
        {
            "quem": "fox",
            "pergunta": [P("Então, com os sinais certos: lucro **R$ 40 mil**, depreciação **R$ 5 mil**, clientes **+R$ 15 mil**, estoque **−R$ 2 mil**, fornecedores **+R$ 6 mil**. Qual o **caixa operacional**?",
                           "So, with the right signs: profit **R$ 40k**, depreciation **R$ 5k**, receivables **+R$ 15k**, inventory **−R$ 2k**, payables **+R$ 6k**. What is **operating cash**?")],
            "resposta": num(CAIXA_OP, 0.5, [(68000, 0.5, "Esse é o número do Tino, com o sinal dos clientes trocado.", "That's Tino's number, with the receivables sign flipped."),
                                             (45000, 0.5, "Faltou o capital de giro: clientes, estoque e fornecedores.", "Working capital is missing: receivables, inventory and payables."),
                                             (34000, 0.5, "O estoque caiu: isso dá caixa (+2.000), não tira.", "Inventory fell: that gives cash (+2,000), it doesn't take it.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Lucro + depreciação, depois os três efeitos do giro.", "Profit + depreciation, then the three working-capital effects."),
                       P("Clientes subiram (−15), estoque caiu (+2), fornecedores subiram (+6).", "Receivables rose (−15), inventory fell (+2), payables rose (+6)."),
                       P("Exemplo resolvido: 40.000 + 5.000 − 15.000 + 2.000 + 6.000 = R$ 38.000.", "Worked example: 40,000 + 5,000 − 15,000 + 2,000 + 6,000 = R$ 38,000.")],
            "regra": P("Caixa operacional = lucro + depreciação − aumento de clientes − aumento de estoque + aumento de fornecedores.", "Operating cash = profit + depreciation − increase in receivables − increase in inventory + increase in payables."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Uma rede de lojas cresceu 40% no ano, teve o maior lucro da história e precisou de um empréstimo para pagar a folha. O comitê pergunta: o que você investiga primeiro?",
                       "A store chain grew 40% in the year, had its biggest profit ever and needed a loan to pay salaries. The committee asks: what do you investigate first?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("A variação do capital de giro: clientes e estoque podem ter crescido mais rápido que o caixa", "The change in working capital: receivables and inventory may have grown faster than cash", True,
               "Isso. Crescimento forte com caixa apertado quase sempre passa pelo giro.", "Right. Strong growth with tight cash almost always runs through working capital."),
            op("Se o lucro foi inventado: quando a DRE está certa, caixa e lucro andam sempre juntos no mês", "Whether the profit was made up: when the income statement is right, cash and profit always move together", False, "Antes de suspeitar de fraude, veja onde o lucro ficou preso.", "Before suspecting fraud, see where the profit got stuck."),
            op("A depreciação", "Depreciation", False, "Depreciação não sai do caixa; ela não explica a falta de dinheiro.", "Depreciation doesn't leave cash; it doesn't explain the shortage.")]},
        "pistas": [P("Lucro alto, caixa baixo: onde o dinheiro pode estar parado?", "High profit, low cash: where could the money be sitting?"),
                   P("Vender 40% mais pede mais estoque e gera mais contas a receber.", "Selling 40% more needs more stock and generates more receivables."),
                   P("Exemplo resolvido: olhe clientes e estoque do começo e do fim do ano. O aumento deles saiu do caixa.", "Worked example: look at receivables and inventory at the start and end of the year. Their increase came out of cash.")],
        "regra": P("Crescimento rápido precisa de caixa para o giro. Um modelo que ignora o giro promete dinheiro que não vai existir.", "Fast growth needs cash for working capital. A model that ignores it promises money that won't exist."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Fornecedores a pagar caíram R$ 8 mil no mês. No caixa operacional, isso entra como…", "Payables fell R$ 8k in the month. In operating cash, that goes in as…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("−R$ 8 mil: a empresa pagou mais do que comprou a prazo", "−R$ 8k: the company paid more than it bought on credit", True, "Isso: passivo que cai consome caixa.", "Right: a liability that falls consumes cash."),
                     op("+R$ 8 mil: a empresa ficou com uma dívida menor, e isso é bom para o caixa", "+R$ 8k: the company ended up with less debt, and that's good for cash", False, "Passivo que cai é dinheiro que saiu para pagar.", "A falling liability is money that went out to pay.")]}}],
    "diario": P("Caixa operacional = lucro + depreciação − aumento do capital de giro. Ativo de giro que sobe tira caixa; passivo de giro que sobe dá caixa (e o contrário quando caem). O caixa sente a variação, não o saldo.",
                "Operating cash = profit + depreciation − increase in working capital. A working-capital asset that rises takes cash; a liability that rises gives cash (and the reverse when they fall). Cash feels the change, not the balance."),
}

# ===================================================================================================
# MUNDO 09 · ASSETS
# ===================================================================================================
CX = cats(("k", "CAPEX (vira ativo e é depreciado)", "CAPEX (becomes an asset and is depreciated)"),
          ("o", "Despesa do período (OPEX)", "Period expense (OPEX)"))
DEPR_FORNO = 60000 / 60
assert DEPR_FORNO == 1000 and 60000 - DEPR_FORNO * 36 == 24000
DEPR_RES = (100000 - 20000) / 8
assert DEPR_RES == 10000

capex = {
    "id": "capex-e-depreciacao", "mundo": "09", "quem": "fox",
    "titulo": P("CAPEX e depreciação", "CAPEX and depreciation"),
    "seo": {"slug": "capex-e-depreciacao-linear",
            "titulo": P("CAPEX e depreciação linear: aula grátis", "CAPEX and straight-line depreciation"),
            "descricao": P("Aprenda o que é CAPEX, como funciona a depreciação linear, valor residual e valor contábil, e a diferença entre investimento e despesa do mês.",
                           "Learn what CAPEX is, how straight-line depreciation, residual value and book value work, and the difference between investment and monthly expense.")},
    "abertura": P("O Almoxarifado de Ativos guarda maquetes de fornos, balcões e geladeiras, cada uma com uma etiqueta: preço, data de compra e vida útil. A Fox pega um forno em miniatura: “Este forno custou R$ 60 mil e vai trabalhar cinco anos. Cobrar tudo dele no primeiro mês seria injusto com janeiro”.",
                  "The Asset Store keeps models of ovens, counters and fridges, each with a tag: price, purchase date and useful life. Fox picks up a miniature oven: “This oven cost R$ 60k and will work for five years. Charging all of it to the first month would be unfair to January”."),
    "licao": {
        "ideia": [P("**CAPEX** é o dinheiro gasto em bens que duram mais de um ano: máquinas, reformas, móveis. Ele sai do caixa na compra, mas **não é despesa do mês**: vira um ativo no balanço.",
                    "**CAPEX** is money spent on goods that last more than a year: machines, refits, furniture. It leaves cash at purchase, but it **isn't the month's expense**: it becomes an asset on the balance sheet."),
                  P("Esse ativo vai para a DRE aos poucos, pela **depreciação**. Na linear: **(custo − valor residual) ÷ vida útil**, todo período igual. O que ainda não foi depreciado é o **valor contábil**.",
                    "That asset reaches the income statement gradually, through **depreciation**. Straight-line: **(cost − residual value) ÷ useful life**, the same every period. What hasn't been depreciated yet is the **book value**.")],
        "termos": [
            termo("CAPEX", "CAPEX", "Investimento em bens duráveis. Sai do caixa na compra e entra no balanço como ativo.", "Investment in durable goods. It leaves cash at purchase and enters the balance sheet as an asset.",
                  "Comprar uma geladeira nova para casa.", "Buying a new fridge for the house.",
                  "O forno de R$ 60 mil do Quiosque Brasa.", "Quiosque Brasa's R$ 60k oven."),
            termo("Vida útil", "Useful life", "Por quanto tempo o bem deve trabalhar para a empresa.", "How long the asset is expected to work for the company.",
                  "Um celular que você usa por uns três anos.", "A phone you use for about three years.",
                  "5 anos (60 meses) para o forno.", "5 years (60 months) for the oven."),
            termo("Valor residual", "Residual value", "Quanto o bem deve valer no fim da vida útil (revenda, sucata).", "How much the asset should be worth at the end of its useful life (resale, scrap).",
                  "O preço do carro usado quando você troca por outro.", "The used car's price when you trade it in.",
                  "R$ 20 mil de revenda de uma máquina de R$ 100 mil.", "R$ 20k resale for a R$ 100k machine."),
            termo("Valor contábil", "Book value", "Custo menos a depreciação acumulada até a data.", "Cost minus depreciation accumulated to date.",
                  "O que sobra do valor do bem nos livros, não no mercado.", "What's left of the asset's value on the books, not in the market.",
                  "Depois de 24 meses, o forno vale R$ 36 mil nos livros.", "After 24 months, the oven is worth R$ 36k on the books."),
        ],
        "exemplo": {
            "contexto": P("Uma gráfica compra uma impressora de **R$ 48 mil**, com vida útil de **4 anos** e **sem valor residual**.", "A print shop buys a **R$ 48k** printer, with a **4-year** useful life and **no residual value**."),
            "passos": [P("Depreciação anual = 48.000 ÷ 4 = **R$ 12.000**; mensal = **R$ 1.000**.", "Annual depreciation = 48,000 ÷ 4 = **R$ 12,000**; monthly = **R$ 1,000**."),
                       P("No mês da compra, o **caixa cai R$ 48 mil**, mas o **lucro cai só R$ 1 mil**.", "In the month of purchase, **cash falls R$ 48k**, but **profit only falls R$ 1k**."),
                       P("Depois de 1 ano, o valor contábil é 48.000 − 12.000 = **R$ 36.000**.", "After 1 year, book value is 48,000 − 12,000 = **R$ 36,000**.")],
            "conclusao": P("O caixa conta a compra; a DRE conta o uso. Num modelo, CAPEX fica numa linha do fluxo de caixa e a depreciação numa linha da DRE.", "Cash counts the purchase; the income statement counts the use. In a model, CAPEX sits in a cash-flow line and depreciation in an income-statement line."),
        },
        "confira": {
            "pergunta": P("Uma máquina de R$ 30 mil, vida útil de 5 anos, sem residual. A depreciação anual é…", "A R$ 30k machine, 5-year life, no residual. Annual depreciation is…"),
            "opcoes": [op("R$ 6.000", "R$ 6,000", True, "Isso: 30.000 ÷ 5.", "Right: 30,000 ÷ 5."),
                       op("R$ 30.000 no primeiro ano", "R$ 30,000 in the first year", False, "Isso trataria a máquina como despesa do ano.", "That would treat the machine as the year's expense."),
                       op("R$ 500", "R$ 500", False, "R$ 500 é por mês (6.000 ÷ 12).", "R$ 500 is per month (6,000 ÷ 12).")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("O forno do Quiosque Brasa custou **R$ 60 mil**, vida útil de **5 anos**, sem valor residual. Qual a **depreciação por mês**?",
                           "Quiosque Brasa's oven cost **R$ 60k**, a **5-year** useful life, no residual value. What is **monthly depreciation**?")],
            "resposta": num(DEPR_FORNO, 0.5, [(12000, 0.5, "R$ 12 mil é por ano. O modelo é mensal.", "R$ 12k is per year. The model is monthly."),
                                              (5000, 0.5, "Você dividiu por 12, mas a vida útil é de 60 meses.", "You divided by 12, but the useful life is 60 months.")], casas=0, unidade=("R$ por mês", "R$ per month")),
            "pistas": [P("5 anos são quantos meses?", "How many months are 5 years?"),
                       P("Custo ÷ vida útil em meses.", "Cost ÷ useful life in months."),
                       P("Exemplo resolvido: 60.000 ÷ 60 = R$ 1.000 por mês.", "Worked example: 60,000 ÷ 60 = R$ 1,000 a month.")],
            "regra": P("Depreciação linear = (custo − residual) ÷ vida útil, no mesmo período do modelo.", "Straight-line depreciation = (cost − residual) ÷ useful life, in the model's period."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Comprei o forno em janeiro, à vista. Então o lucro de janeiro caiu R$ 60 mil, e o forno não vale mais nada, né?",
                           "I bought the oven in January, upfront. So January's profit fell R$ 60k, and the oven is worth nothing now, right?")],
            "previsao": {"pergunta": P("No mês da compra, quanto o forno tira do lucro de janeiro?", "In the month of purchase, how much does the oven take off January's profit?"),
                         "opcoes": [P("R$ 60 mil", "R$ 60k"), P("R$ 1 mil", "R$ 1k"), P("Nada", "Nothing")], "certa": 1,
                         "explica": P("Só a depreciação do mês, R$ 1 mil. Os R$ 60 mil saem do caixa, não do lucro.", "Only the month's depreciation, R$ 1k. The R$ 60k leaves cash, not profit.")},
            "bancada": {"tipo": "planilha", "titulo": P("Forno do Quiosque Brasa nos livros", "Quiosque Brasa's oven on the books"),
                        "instrucao": P("Mude **só os meses de uso** até o valor contábil do forno ser exatamente R$ 24.000.", "Change **only months in use** until the oven's book value is exactly R$ 24,000."),
                        "celulas": [cel("B2", "Custo do forno (CAPEX)", "Oven cost (CAPEX)", 60000), cel("B3", "Vida útil", "Useful life", 60, fmt="int", un=("meses", "months")),
                                    cel("B4", "Depreciação mensal", "Monthly depreciation", formula="=B2/B3"),
                                    cel("B5", "Meses de uso", "Months in use", 1, fmt="int"),
                                    cel("B6", "Depreciação acumulada", "Accumulated depreciation", formula="=B4*B5"),
                                    cel("B7", "Valor contábil", "Book value", formula="=B2-B6")],
                        "editaveis": ["B5"], "saida": "B7",
                        "meta": {"tipo": "alvo", "celula": "B7", "min": 24000, "max": 24000}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Depois de 36 meses o forno vale R$ 24 mil nos livros. Em janeiro, o lucro caiu R$ 1 mil e o caixa R$ 60 mil. O que é verdade?",
                                                          "After 36 months the oven is worth R$ 24k on the books. In January, profit fell R$ 1k and cash fell R$ 60k. What's true?"), "opcoes": [
                op("Os dois: o caixa conta a compra, o lucro conta o uso mês a mês", "Both: cash counts the purchase, profit counts the use month by month", True,
                   "Isso. Um modelo precisa das duas linhas: CAPEX no caixa, depreciação na DRE.", "Right. A model needs both lines: CAPEX in cash, depreciation in the income statement."),
                op("Só o caixa: depreciação é invenção contábil e não corresponde a nada", "Only cash: depreciation is an accounting invention that means nothing real", False, "A depreciação mostra o custo de usar o forno; sem ela, os meses seguintes pareceriam lucrar mais do que lucram.", "Depreciation shows the cost of using the oven; without it, later months would look more profitable than they are."),
                op("Só o lucro: o caixa se recupera sozinho", "Only profit: cash recovers on its own", False, "O dinheiro saiu de verdade em janeiro.", "The money really left in January.")]},
            "pistas": [P("Cada mês tira R$ 1.000 do valor contábil.", "Each month takes R$ 1,000 off book value."),
                       P("Faltam 60.000 − 24.000 = 36.000 de depreciação.", "You need 60,000 − 24,000 = 36,000 of depreciation."),
                       P("Exemplo resolvido: 36.000 ÷ 1.000 = 36 meses. Digite 36.", "Worked example: 36,000 ÷ 1,000 = 36 months. Type 36.")],
            "regra": P("CAPEX sai do caixa na compra; a depreciação vai para a DRE ao longo da vida útil; o valor contábil é o que ainda não foi depreciado.", "CAPEX leaves cash at purchase; depreciation goes to the income statement over the useful life; book value is what hasn't been depreciated yet."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Uma máquina de embalar custa **R$ 100 mil**, dura **8 anos** e deve ser revendida por **R$ 20 mil** no fim. Qual a **depreciação anual**?",
                           "A packing machine costs **R$ 100k**, lasts **8 years** and should resell for **R$ 20k** at the end. What is **annual depreciation**?")],
            "resposta": num(DEPR_RES, 0.5, [(12500, 0.5, "Você esqueceu o valor residual: a máquina não vai a zero.", "You forgot the residual value: the machine doesn't go to zero."),
                                            (15000, 0.5, "O residual sai do custo antes de dividir: (100 − 20) ÷ 8.", "The residual comes off the cost before dividing: (100 − 20) ÷ 8.")], casas=0, unidade=("R$ por ano", "R$ per year")),
            "pistas": [P("Quanto do custo a máquina vai realmente perder em 8 anos?", "How much of its cost will the machine actually lose in 8 years?"),
                       P("(custo − residual) ÷ vida útil.", "(cost − residual) ÷ useful life."),
                       P("Exemplo resolvido: (100.000 − 20.000) ÷ 8 = R$ 10.000 por ano.", "Worked example: (100,000 − 20,000) ÷ 8 = R$ 10,000 a year.")],
            "regra": P("Só se deprecia o que o bem vai perder: custo menos valor residual.", "You only depreciate what the asset will lose: cost minus residual value."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: num restaurante novo, o que é **CAPEX** e o que é **despesa do mês**?", "Committee case: in a new restaurant, what is **CAPEX** and what is the **month's expense**?")],
        "bancada": {"tipo": "classificar", "titulo": P("Gastos do restaurante", "Restaurant outlays"), "categorias": CX, "itens": [
            {"texto": P("**Fogão industrial** novo", "New **industrial stove**"), "certa": "k", "fb": P("Dura anos: CAPEX.", "It lasts years: CAPEX.")},
            {"texto": P("**Conserto de rotina** de uma torneira", "**Routine repair** of a tap"), "certa": "o", "fb": P("Mantém o que existe, sem aumentar a vida útil: despesa.", "It keeps what exists, without extending its life: expense.")},
            {"texto": P("**Reforma que amplia** o salão em 20 lugares", "**Refit that expands** the dining room by 20 seats"), "certa": "k", "fb": P("Aumenta a capacidade por anos: CAPEX.", "It increases capacity for years: CAPEX.")},
            {"texto": P("**Troca de lâmpadas** queimadas", "**Replacing** burnt-out **bulbs**"), "certa": "o", "fb": P("Gasto pequeno e recorrente: despesa.", "A small, recurring outlay: expense.")},
            {"texto": P("**Sistema de caixa** com licença de uso por 5 anos", "**Point-of-sale system** with a 5-year licence"), "certa": "k", "fb": P("Ativo intangível que dura 5 anos: CAPEX, amortizado.", "An intangible asset that lasts 5 years: CAPEX, amortised.")},
        ]},
        "resposta": {"tipo": "meta"},
        "pistas": [P("O gasto cria algo que serve por mais de um ano?", "Does the outlay create something that serves for more than a year?"),
                   P("Conserto que só mantém é despesa; reforma que amplia é investimento.", "A repair that only maintains is an expense; a refit that expands is an investment."),
                   P("Exemplo resolvido: fogão, reforma e sistema = CAPEX; conserto e lâmpadas = despesa.", "Worked example: stove, refit and system = CAPEX; repair and bulbs = expense.")],
        "regra": P("CAPEX cria ou amplia algo que dura mais de um ano; manutenção do dia a dia é despesa. Intangíveis (software, licenças) se amortizam como a depreciação.", "CAPEX creates or expands something that lasts more than a year; day-to-day upkeep is an expense. Intangibles (software, licences) are amortised like depreciation."),
    },
    "revisao": [{"quem": "tino", "pergunta": P("A depreciação de R$ 5 mil do mês apareceu na DRE. Ela também sai do caixa?", "This month's R$ 5k depreciation showed up on the income statement. Does it also leave cash?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Não: o dinheiro saiu na compra; a depreciação só distribui o custo no tempo", "No: the money left at purchase; depreciation only spreads the cost over time", True, "Isso: por isso ela volta somada no caixa operacional.", "Right: that's why it's added back in operating cash."),
                     op("Sim: todo mês sai do banco a parcela da depreciação, até o forno ser pago", "Yes: every month the depreciation instalment leaves the bank, until the oven is paid", False, "Nenhum dinheiro sai por depreciar.", "No money leaves through depreciation.")]}}],
    "diario": P("CAPEX sai do caixa na compra e vira ativo. A depreciação leva o custo à DRE aos poucos: (custo − residual) ÷ vida útil. Valor contábil = custo − depreciação acumulada. Conserto de rotina é despesa; o que cria ou amplia por mais de um ano é CAPEX.",
                "CAPEX leaves cash at purchase and becomes an asset. Depreciation carries the cost to the income statement gradually: (cost − residual) ÷ useful life. Book value = cost − accumulated depreciation. Routine repairs are expenses; what creates or expands for over a year is CAPEX."),
}

# ---------------------------------------------------------------------------------------------------
IMOB_1 = 200000 + 50000 - 30000
IMOB_2 = IMOB_1 + 40000 - 34000
assert IMOB_1 == 220000 and IMOB_2 == 226000
assert IMOB_1 + 40000 - 43000 - 226000 == -9000
DEPR_AURORA = 300000 / 10 + 60000 / 5
assert DEPR_AURORA == 42000

calendario = {
    "id": "o-calendario-de-ativos", "mundo": "09", "quem": "vera",
    "titulo": P("O calendário de ativos", "The asset schedule"),
    "seo": {"slug": "calendario-de-ativos-capex-manutencao",
            "titulo": P("Calendário de ativos e CAPEX de manutenção", "Asset schedule and maintenance CAPEX"),
            "descricao": P("Aprenda a montar o calendário de ativos de um modelo: saldo inicial, CAPEX, depreciação e saldo final, com checagem e CAPEX de manutenção.",
                           "Learn to build a model's asset schedule: opening balance, CAPEX, depreciation and closing balance, with a check and maintenance CAPEX.")},
    "abertura": P("Na parede do Almoxarifado há um quadro com colunas de anos e uma única regra escrita a giz: “começo + compras − desgaste = fim”. A Vera bate o giz na lousa: “Esse é o calendário de ativos. Se ele não fecha com o balanço, o modelo inteiro está torto”.",
                  "On the Asset Store wall there's a board with year columns and a single rule in chalk: “start + purchases − wear = end”. Vera taps the chalk on the board: “That's the asset schedule. If it doesn't match the balance sheet, the whole model is crooked”."),
    "licao": {
        "ideia": [P("O **calendário de ativos** acompanha o imobilizado período a período: **saldo inicial + CAPEX − depreciação = saldo final**. O saldo final de um ano é o inicial do seguinte.",
                    "The **asset schedule** tracks fixed assets period by period: **opening balance + CAPEX − depreciation = closing balance**. One year's closing balance is the next year's opening."),
                  P("Há dois tipos de CAPEX: o de **expansão** (mais capacidade) e o de **manutenção** (repor o que se desgasta). No longo prazo, o de manutenção anda perto da depreciação; se ficar abaixo por anos, os ativos envelhecem.",
                    "There are two kinds of CAPEX: **expansion** (more capacity) and **maintenance** (replacing what wears out). Over the long run, maintenance CAPEX stays close to depreciation; if it stays below for years, the assets age.")],
        "termos": [
            termo("Imobilizado", "Fixed assets (PP&E)", "Bens físicos de uso duradouro: máquinas, móveis, reformas, veículos.", "Long-lived physical goods: machines, furniture, refits, vehicles.",
                  "Os móveis e eletrodomésticos de uma casa.", "A home's furniture and appliances.",
                  "R$ 200 mil de equipamentos no início do ano.", "R$ 200k of equipment at the start of the year."),
            termo("CAPEX de manutenção", "Maintenance CAPEX", "Investimento para repor ativos que se desgastam, sem aumentar a capacidade.", "Investment to replace wearing assets, without increasing capacity.",
                  "Trocar os pneus do carro.", "Replacing the car's tyres."),
            termo("CAPEX de expansão", "Expansion CAPEX", "Investimento que aumenta a capacidade: loja nova, máquina a mais.", "Investment that increases capacity: a new shop, an extra machine.",
                  "Comprar um segundo carro para a família.", "Buying a second car for the family."),
            termo("Amortização (de intangível)", "Amortisation (of intangibles)", "A “depreciação” de ativos sem corpo: software, licenças, marcas compradas.", "The “depreciation” of assets with no physical form: software, licences, bought brands.",
                  "A licença de um programa paga por 3 anos.", "A programme licence paid for 3 years."),
        ],
        "exemplo": {
            "contexto": P("Uma padaria começa o ano com **R$ 80 mil** de equipamentos, compra **R$ 20 mil** e deprecia **R$ 15 mil**.", "A bakery starts the year with **R$ 80k** of equipment, buys **R$ 20k** and depreciates **R$ 15k**."),
            "passos": [P("Saldo final = 80.000 + 20.000 − 15.000 = **R$ 85.000**.", "Closing balance = 80,000 + 20,000 − 15,000 = **R$ 85,000**."),
                       P("No ano seguinte, começa com **R$ 85.000**.", "The next year starts at **R$ 85,000**."),
                       P("Checagem: o saldo final do calendário tem que ser igual ao imobilizado do balanço.", "Check: the schedule's closing balance must equal fixed assets on the balance sheet.")],
            "conclusao": P("O calendário liga três demonstrações: CAPEX vem do fluxo de caixa, depreciação vai para a DRE e o saldo vai para o balanço.", "The schedule links three statements: CAPEX comes from the cash flow, depreciation goes to the income statement and the balance goes to the balance sheet."),
        },
        "confira": {
            "pergunta": P("Saldo inicial de R$ 50 mil, CAPEX de R$ 10 mil, depreciação de R$ 8 mil. O saldo final é…", "Opening balance R$ 50k, CAPEX R$ 10k, depreciation R$ 8k. The closing balance is…"),
            "opcoes": [op("R$ 52 mil", "R$ 52k", True, "Isso: 50 + 10 − 8.", "Right: 50 + 10 − 8."),
                       op("R$ 68 mil", "R$ 68k", False, "A depreciação tira, não soma.", "Depreciation subtracts, it doesn't add."),
                       op("R$ 60 mil", "R$ 60k", False, "Faltou tirar a depreciação.", "Depreciation still needs taking off.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("O imobilizado da Rota Fresca começa o ano 1 com **R$ 200 mil**. No ano há **R$ 50 mil de CAPEX** e **R$ 30 mil de depreciação**. Qual o **saldo final** do ano 1?",
                           "Rota Fresca's fixed assets start year 1 at **R$ 200k**. During the year there's **R$ 50k of CAPEX** and **R$ 30k of depreciation**. What is the year-1 **closing balance**?")],
            "resposta": num(IMOB_1, 0.5, [(280000, 0.5, "A depreciação diminui o saldo.", "Depreciation reduces the balance."),
                                          (250000, 0.5, "Faltou tirar a depreciação do ano.", "The year's depreciation still needs taking off.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Começo + compras − desgaste.", "Start + purchases − wear."),
                       P("200.000 + 50.000 − 30.000.", "200,000 + 50,000 − 30,000."),
                       P("Exemplo resolvido: 200.000 + 50.000 − 30.000 = R$ 220.000.", "Worked example: 200,000 + 50,000 − 30,000 = R$ 220,000.")],
            "regra": P("Saldo final = saldo inicial + CAPEX − depreciação. O final de um período é o inicial do seguinte.", "Closing balance = opening balance + CAPEX − depreciation. One period's closing is the next one's opening."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Estendi o calendário para o ano 2, mas a checagem contra o balanço do contador acendeu.", "I extended the schedule to year 2, but the check against the accountant's balance sheet lit up.")],
            "dados": {"legenda": P("Relatório do contador · imobilizado da Rota Fresca, em R$", "Accountant's report · Rota Fresca's fixed assets, in R$"),
                      "colunas": [P("ano", "year"), P("CAPEX", "CAPEX"), P("depreciação", "depreciation"), P("saldo final", "closing balance")],
                      "linhas": [["1", 50000, 30000, 220000], ["2", 40000, 34000, 226000]]},
            "previsao": {"pergunta": P("A checagem mostra **−9.000**. O que você suspeita?", "The check shows **−9,000**. What do you suspect?"),
                         "opcoes": [P("CAPEX do ano 2 digitado a menos", "Year-2 CAPEX typed too low"), P("Depreciação do ano 2 com dígitos trocados", "Year-2 depreciation with swapped digits"), P("Saldo inicial errado", "Wrong opening balance")], "certa": 1,
                         "explica": P("9.000 é 43.000 − 34.000: os dígitos 3 e 4 trocaram de lugar. Diferenças múltiplas de 9 costumam ser dígitos trocados ou um zero a mais ou a menos.",
                                      "9,000 is 43,000 − 34,000: the digits 3 and 4 swapped places. Gaps that are multiples of 9 often mean swapped digits or one zero too many or too few.")},
            "bancada": {"tipo": "planilha", "titulo": P("Calendário de ativos da Rota Fresca", "Rota Fresca's asset schedule"),
                        "instrucao": P("Compare com o relatório e corrija a entrada errada até a checagem dar zero.", "Compare with the report and fix the wrong input until the check shows zero."),
                        "celulas": [cel("B2", "Saldo inicial do ano 1", "Year 1 opening balance", 200000), cel("B3", "CAPEX do ano 1", "Year 1 CAPEX", 50000),
                                    cel("B4", "Depreciação do ano 1", "Year 1 depreciation", 30000), cel("B5", "Saldo final do ano 1", "Year 1 closing balance", formula="=B2+B3-B4"),
                                    cel("B6", "CAPEX do ano 2", "Year 2 CAPEX", 40000), cel("B7", "Depreciação do ano 2", "Year 2 depreciation", 43000),
                                    cel("B8", "Saldo final do ano 2", "Year 2 closing balance", formula="=B5+B6-B7"),
                                    cel("B9", "Imobilizado no balanço do ano 2", "Fixed assets on the year-2 balance sheet", 226000),
                                    cel("B10", "Checagem: calendário − balanço", "Check: schedule − balance sheet", formula="=B8-B9", check=True)],
                        "meta": {"tipo": "checks", "valores": {"B7": 34000, "B9": 226000}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Compare cada entrada do ano 2 com a linha do relatório.", "Compare each year-2 input with the report's row."),
                       P("Diferença de 9.000 com dígitos 3 e 4: procure 34.000 escrito ao contrário.", "A 9,000 gap with digits 3 and 4: look for 34,000 written backwards."),
                       P("Exemplo resolvido: a depreciação do ano 2 está 43.000 e devia ser 34.000. Corrija B7.", "Worked example: year-2 depreciation is 43,000 and should be 34,000. Fix B7.")],
            "concluir": P("Com 34.000, o saldo final do ano 2 é R$ 226.000, igual ao balanço.", "With 34,000, the year-2 closing balance is R$ 226,000, matching the balance sheet."),
            "regra": P("O calendário de ativos tem checagem contra o balanço. Diferença múltipla de 9 é pista de dígitos trocados ou de um zero a mais ou a menos.", "The asset schedule has a check against the balance sheet. A gap that's a multiple of 9 hints at swapped digits or one zero too many or too few."),
        },
        {
            "quem": "fox",
            "pergunta": [P("Um cliente do instituto deprecia **R$ 30 mil por ano** e, há quatro anos, investe só **R$ 5 mil por ano** em CAPEX. O lucro está ótimo. O que você conclui?",
                           "An institute client depreciates **R$ 30k a year** and, for four years, has only invested **R$ 5k a year** in CAPEX. Profit looks great. What do you conclude?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Os ativos estão envelhecendo: logo vai ser preciso repor, e o caixa futuro vai sentir", "The assets are ageing: replacement will be needed soon, and future cash will feel it", True,
                   "Isso. CAPEX muito abaixo da depreciação por anos é um sinal de alerta, não uma economia.", "Right. CAPEX far below depreciation for years is a warning sign, not a saving."),
                op("A empresa está economizando muito bem", "The company is saving very well", False, "Adiar a reposição só empurra o gasto para frente, e às vezes cobra juros em quebra de máquina.", "Postponing replacement only pushes the outlay forward, sometimes with interest in breakdowns."),
                op("A depreciação está errada e deveria ser R$ 5 mil, para ficar igual ao que foi investido no ano", "Depreciation is wrong and should be R$ 5k, to match exactly what was invested during the year", False, "A depreciação reflete o desgaste dos ativos que existem, não o quanto se investe.", "Depreciation reflects the wear on existing assets, not how much is invested.")]},
            "pistas": [P("O que a depreciação mede? E o CAPEX de manutenção, o que repõe?", "What does depreciation measure? And what does maintenance CAPEX replace?"),
                       P("Se o desgaste é 30 e a reposição é 5, o que acontece com a idade dos equipamentos?", "If wear is 30 and replacement is 5, what happens to the equipment's age?"),
                       P("Exemplo resolvido: em quatro anos, 120 mil de desgaste e 20 mil de reposição. Os ativos ficam velhos e uma conta grande de reposição está chegando.", "Worked example: over four years, 120k of wear and 20k of replacement. The assets get old and a big replacement bill is coming.")],
            "regra": P("No longo prazo, CAPEX de manutenção anda perto da depreciação. Muito abaixo por anos = ativos envelhecendo e caixa futuro comprometido.", "Over the long run, maintenance CAPEX stays close to depreciation. Far below for years = ageing assets and committed future cash."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: a expansão na Praça Aurora tem **R$ 300 mil de obra** (vida útil de 10 anos) e **R$ 60 mil de mobiliário** (vida útil de 5 anos), sem residual. Qual a **depreciação anual** total?",
                       "Committee case: the Praça Aurora expansion has **R$ 300k of build-out** (10-year life) and **R$ 60k of furniture** (5-year life), no residual. What is total **annual depreciation**?")],
        "resposta": num(DEPR_AURORA, 0.5, [(36000, 0.5, "Você usou 10 anos para tudo. O mobiliário dura 5.", "You used 10 years for everything. The furniture lasts 5."),
                                           (72000, 0.5, "Você usou 5 anos para tudo. A obra dura 10.", "You used 5 years for everything. The build-out lasts 10.")], casas=0, unidade=("R$ por ano", "R$ per year")),
        "pistas": [P("Cada ativo tem sua vida útil: calcule separado e some.", "Each asset has its own life: calculate separately and add."),
                   P("300.000 ÷ 10 e 60.000 ÷ 5.", "300,000 ÷ 10 and 60,000 ÷ 5."),
                   P("Exemplo resolvido: 30.000 + 12.000 = R$ 42.000 por ano.", "Worked example: 30,000 + 12,000 = R$ 42,000 a year.")],
        "regra": P("Ativos com vidas úteis diferentes ficam em linhas separadas no calendário, cada um com sua depreciação.", "Assets with different useful lives sit on separate schedule lines, each with its own depreciation."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Saldo inicial de R$ 120 mil, CAPEX de R$ 30 mil, depreciação de R$ 25 mil. O saldo final é…", "Opening balance R$ 120k, CAPEX R$ 30k, depreciation R$ 25k. The closing balance is…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("R$ 125 mil", "R$ 125k", True, "Isso: 120 + 30 − 25.", "Right: 120 + 30 − 25."),
                     op("R$ 175 mil", "R$ 175k", False, "A depreciação diminui o saldo.", "Depreciation reduces the balance.")]}}],
    "diario": P("Calendário de ativos: saldo inicial + CAPEX − depreciação = saldo final, que vira o inicial do próximo período e confere com o balanço. Cada classe de ativo com sua vida útil. CAPEX de manutenção anda perto da depreciação; muito abaixo por anos é alerta.",
                "Asset schedule: opening balance + CAPEX − depreciation = closing balance, which becomes the next period's opening and matches the balance sheet. Each asset class with its own life. Maintenance CAPEX stays near depreciation; far below for years is a warning."),
}

# ===================================================================================================
# MUNDO 10 · FUNDING
# ===================================================================================================
P0, I0 = 120000, 0.01
SAC_1 = P0 / 12 + P0 * I0
assert SAC_1 == 11200
assert 7500 <= P0 / 18 + 1200 <= 8000 and 7500 <= P0 / 19 + 1200 <= 8000 and P0 / 17 + 1200 > 8000 and P0 / 20 + 1200 < 7500
PRICE = P0 * I0 / (1 - (1 + I0) ** -12)
assert 10661 < PRICE < 10662
JUROS_SAC = sum((P0 - P0 / 12 * k) * I0 for k in range(12))
JUROS_PRICE = PRICE * 12 - P0
assert abs(JUROS_SAC - 7800) < 1e-6 and JUROS_PRICE > JUROS_SAC

divida = {
    "id": "juros-e-amortizacao", "mundo": "10", "quem": "fox",
    "titulo": P("Juros e amortização", "Interest and repayment"),
    "seo": {"slug": "tabela-sac-e-price-amortizacao",
            "titulo": P("Tabela SAC e Price: amortização", "SAC and Price tables: loan repayment"),
            "descricao": P("Aprenda a montar o cronograma de uma dívida: juros sobre o saldo, amortização, parcela, tabelas SAC e Price, e o que vai para a DRE.",
                           "Learn to build a debt schedule: interest on the balance, principal repayment, instalment, the SAC and Price tables, and what goes to the income statement.")},
    "abertura": P("O Cofre da Tesouraria tem uma porta pesada e, lá dentro, pilhas de contratos de empréstimo. A Fox abre um deles: “Uma dívida tem duas partes que andam juntas e não se misturam: o aluguel do dinheiro, que são os juros, e a devolução do dinheiro, que é a amortização”.",
                  "The Treasury Vault has a heavy door and, inside, stacks of loan contracts. Fox opens one: “A debt has two parts that travel together and don't mix: the rent on the money, which is interest, and giving the money back, which is repayment”."),
    "licao": {
        "ideia": [P("A cada mês, a dívida cobra **juros sobre o saldo devedor** e a empresa devolve uma parte do principal, a **amortização**. **Parcela = juros + amortização**; **saldo novo = saldo − amortização**.",
                    "Each month, the debt charges **interest on the outstanding balance** and the company returns part of the principal, the **repayment**. **Instalment = interest + repayment**; **new balance = balance − repayment**."),
                  P("Na **tabela SAC**, a amortização é constante e a parcela cai com o tempo. Na **tabela Price**, a parcela é constante e a amortização cresce. Só os **juros** vão para a DRE; a amortização reduz a dívida e o caixa.",
                    "In the **SAC table**, repayment is constant and the instalment falls over time. In the **Price table**, the instalment is constant and repayment grows. Only **interest** goes to the income statement; repayment reduces debt and cash.")],
        "termos": [
            termo("Principal", "Principal", "O valor emprestado, que precisa voltar.", "The amount borrowed, which has to go back.",
                  "Os R$ 1.000 que um amigo te emprestou.", "The R$ 1,000 a friend lent you.",
                  "R$ 120 mil para a cozinha nova.", "R$ 120k for the new kitchen."),
            termo("Amortização", "Repayment (principal)", "A parte da parcela que devolve o principal e reduz o saldo.", "The part of the instalment that returns principal and reduces the balance.",
                  "Cada pedaço que você devolve ao amigo.", "Each piece you pay back to your friend.",
                  "R$ 10 mil por mês numa SAC de 12 meses.", "R$ 10k a month in a 12-month SAC."),
            termo("Tabela SAC", "SAC (constant repayment)", "Sistema de amortização constante: parcela começa alta e cai.", "Constant repayment system: the instalment starts high and falls.",
                  "Pagar a mesma fatia da dívida todo mês, mais os juros do que falta.", "Paying the same slice of the debt each month, plus interest on what's left."),
            termo("Tabela Price", "Price (constant instalment)", "Parcela igual todo mês; no começo é quase toda juros.", "The same instalment every month; at first it's almost all interest.",
                  "O financiamento do carro com prestações fixas.", "The car loan with fixed payments."),
        ],
        "exemplo": {
            "contexto": P("Um empréstimo de **R$ 60 mil** em SAC de **6 meses**, juros de **2% ao mês**.", "A **R$ 60k** loan on a **6-month** SAC, **2% a month** interest."),
            "passos": [P("Amortização = 60.000 ÷ 6 = **R$ 10.000 por mês**.", "Repayment = 60,000 ÷ 6 = **R$ 10,000 a month**."),
                       P("Mês 1: juros = 60.000 × 2% = R$ 1.200; parcela = **R$ 11.200**; saldo = 50.000.", "Month 1: interest = 60,000 × 2% = R$ 1,200; instalment = **R$ 11,200**; balance = 50,000."),
                       P("Mês 2: juros = 50.000 × 2% = R$ 1.000; parcela = **R$ 11.000**. Cai todo mês.", "Month 2: interest = 50,000 × 2% = R$ 1,000; instalment = **R$ 11,000**. It falls every month.")],
            "conclusao": P("Na DRE de cada mês entram só os juros (1.200, 1.000…). Os 10.000 de amortização saem do caixa e da dívida.", "Each month's income statement only gets the interest (1,200, 1,000…). The 10,000 repayment leaves cash and debt."),
        },
        "confira": {
            "pergunta": P("Dívida de R$ 50 mil, juros de 1,5% ao mês. Os juros do primeiro mês são…", "R$ 50k debt, 1.5% monthly interest. The first month's interest is…"),
            "opcoes": [op("R$ 750", "R$ 750", True, "Isso: 50.000 × 1,5%.", "Right: 50,000 × 1.5%."),
                       op("R$ 7.500", "R$ 7,500", False, "Confira a vírgula: 1,5% de 50.000 = 750.", "Check the decimal: 1.5% of 50,000 = 750."),
                       op("R$ 9.000", "R$ 9,000", False, "Isso seria 1,5% × 12 meses × 50.000; os juros do mês são de um mês só.", "That would be 1.5% × 12 months × 50,000; the month's interest is for one month only.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("O Quiosque Brasa pegou **R$ 120 mil** em SAC de **12 meses**, juros de **1% ao mês**. Qual a **primeira parcela**?",
                           "Quiosque Brasa borrowed **R$ 120k** on a **12-month** SAC, **1% a month** interest. What is the **first instalment**?")],
            "resposta": num(SAC_1, 0.5, [(10000, 0.5, "Essa é só a amortização. Faltam os juros do mês.", "That's only the repayment. The month's interest is missing."),
                                         (1200, 0.5, "Esses são só os juros. Falta a amortização.", "That's only the interest. The repayment is missing.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Amortização = principal ÷ número de meses.", "Repayment = principal ÷ number of months."),
                       P("Juros do mês 1 = saldo inteiro × 1%.", "Month 1 interest = whole balance × 1%."),
                       P("Exemplo resolvido: 120.000 ÷ 12 = 10.000; 120.000 × 1% = 1.200; parcela = R$ 11.200.", "Worked example: 120,000 ÷ 12 = 10,000; 120,000 × 1% = 1,200; instalment = R$ 11,200.")],
            "regra": P("Parcela = amortização + juros sobre o saldo. Na SAC, a amortização é o principal ÷ prazo.", "Instalment = repayment + interest on the balance. In SAC, repayment is principal ÷ term."),
        },
        {
            "quem": "tino",
            "pergunta": [P("A parcela de R$ 11.200 aperta o caixa do quiosque, que aguenta no máximo **R$ 8.000 por mês**. Dá para resolver?",
                           "The R$ 11,200 instalment squeezes the kiosk's cash, which can handle at most **R$ 8,000 a month**. Can we fix it?")],
            "previsao": {"pergunta": P("Esticar o prazo da SAC baixa a primeira parcela. E o total de juros pagos?", "Stretching the SAC term lowers the first instalment. And the total interest paid?"),
                         "opcoes": [P("Sobe", "Rises"), P("Cai", "Falls"), P("Fica igual", "Stays the same")], "certa": 0,
                         "explica": P("Com prazo maior, o saldo demora mais a cair, e os juros incidem sobre ele por mais meses. A parcela alivia hoje e o custo total sobe.",
                                      "With a longer term, the balance takes longer to fall, and interest applies to it for more months. The instalment eases today and the total cost rises.")},
            "bancada": {"tipo": "planilha", "titulo": P("Primeiras parcelas da SAC do Quiosque Brasa", "First instalments of Quiosque Brasa's SAC"),
                        "instrucao": P("Mude **só o prazo** até a primeira parcela ficar entre R$ 7.500 e R$ 8.000.", "Change **only the term** until the first instalment is between R$ 7,500 and R$ 8,000."),
                        "celulas": [cel("B2", "Principal", "Principal", 120000), cel("B3", "Juros ao mês", "Monthly interest", 0.01, fmt="pct"),
                                    cel("B4", "Prazo", "Term", 12, fmt="int", un=("meses", "months")),
                                    cel("B5", "Amortização mensal", "Monthly repayment", formula="=B2/B4"),
                                    cel("B6", "Juros do mês 1", "Month 1 interest", formula="=B2*B3"),
                                    cel("B7", "Parcela do mês 1", "Month 1 instalment", formula="=B5+B6"),
                                    cel("B8", "Saldo depois do mês 1", "Balance after month 1", formula="=B2-B5"),
                                    cel("B9", "Juros do mês 2", "Month 2 interest", formula="=B8*B3"),
                                    cel("B10", "Parcela do mês 2", "Month 2 instalment", formula="=B5+B9")],
                        "editaveis": ["B4"], "saida": "B7",
                        "meta": {"tipo": "alvo", "celula": "B7", "min": 7500, "max": 8000}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Com 18 ou 19 meses a parcela cabe. O que vai para a DRE do mês 1?", "With 18 or 19 months the instalment fits. What goes to month 1's income statement?"), "opcoes": [
                op("Só os juros de R$ 1.200; a amortização reduz a dívida e sai do caixa", "Only the R$ 1,200 interest; repayment reduces debt and leaves cash", True,
                   "Isso. Na DRE, juros; no caixa, a parcela inteira; no balanço, a dívida menor.", "Right. Income statement: interest; cash: the whole instalment; balance sheet: a smaller debt."),
                op("A parcela inteira, porque foi esse o valor que saiu da conta no mês", "The whole instalment, because that's the amount that left the account that month", False, "Devolver o principal não é despesa: é devolver o que era dos outros.", "Returning principal isn't an expense: it's giving back what belonged to others."),
                op("Nada, porque é dívida", "Nothing, because it's debt", False, "Os juros são o custo do dinheiro emprestado: entram na DRE.", "Interest is the cost of borrowed money: it goes on the income statement.")]},
            "pistas": [P("Os juros do mês 1 são R$ 1.200 com qualquer prazo. Sobra quanto para a amortização?", "Month 1 interest is R$ 1,200 with any term. How much is left for repayment?"),
                       P("Amortização até 8.000 − 1.200 = 6.800; prazo ≥ 120.000 ÷ 6.800.", "Repayment up to 8,000 − 1,200 = 6,800; term ≥ 120,000 ÷ 6,800."),
                       P("Exemplo resolvido: 120.000 ÷ 6.800 ≈ 17,6; com 18 meses, parcela = 6.666,67 + 1.200 = R$ 7.866,67. Digite 18.", "Worked example: 120,000 ÷ 6,800 ≈ 17.6; with 18 months, instalment = 6,666.67 + 1,200 = R$ 7,866.67. Type 18.")],
            "regra": P("Prazo maior alivia a parcela e aumenta o total de juros. Na DRE vão só os juros.", "A longer term eases the instalment and raises total interest. Only interest goes to the income statement."),
        },
        {
            "quem": "vera",
            "pergunta": [P("O banco oferece a mesma dívida (**R$ 120 mil**, **12 meses**, **1% ao mês**) em **Price**, com parcela fixa. Qual a **parcela**?",
                           "The bank offers the same debt (**R$ 120k**, **12 months**, **1% a month**) on the **Price** table, with a fixed instalment. What is the **instalment**?")],
            "resposta": num(PRICE, 1, [(SAC_1, 0.5, "Essa é a primeira parcela da SAC. Na Price a parcela é igual todo mês, e menor no começo.", "That's the first SAC instalment. In Price the instalment is the same every month, and lower at first."),
                                       (10000, 0.5, "Assim não há juros. A Price embute os juros na parcela fixa.", "That way there's no interest. Price builds interest into the fixed instalment.")], casas=2, unidade=("R$", "R$")),
            "pistas": [P("A parcela fixa é aquela cujo valor presente, a 1% ao mês, dá exatamente os R$ 120 mil.", "The fixed instalment is the one whose present value, at 1% a month, comes to exactly R$ 120k."),
                       P("Fórmula: parcela = principal × i ÷ (1 − (1 + i)^−n).", "Formula: instalment = principal × i ÷ (1 − (1 + i)^−n)."),
                       P("Exemplo resolvido: 120.000 × 0,01 ÷ (1 − 1,01^−12) ≈ R$ 10.661,85.", "Worked example: 120,000 × 0.01 ÷ (1 − 1.01^−12) ≈ R$ 10,661.85.")],
            "regra": P("Price: parcela = P × i ÷ (1 − (1 + i)^−n). Parcela igual, juros caindo e amortização crescendo ao longo do tempo.", "Price: instalment = P × i ÷ (1 − (1 + i)^−n). The same instalment, interest falling and repayment growing over time."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Pergunta do comitê: entre a SAC e a Price do mesmo empréstimo (R$ 120 mil, 12 meses, 1% ao mês), qual paga **menos juros no total**, e por quê?",
                       "Committee question: between the SAC and the Price for the same loan (R$ 120k, 12 months, 1% a month), which pays **less total interest**, and why?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("A SAC: devolve mais principal no começo, então os juros incidem sobre um saldo menor", "SAC: it returns more principal early, so interest applies to a smaller balance", True,
               "Isso: R$ 7.800 de juros na SAC contra uns R$ 7.942 na Price. Em troca, a SAC aperta mais o caixa no começo.", "Right: R$ 7,800 of interest in SAC against about R$ 7,942 in Price. In exchange, SAC squeezes cash harder at first."),
            op("A Price, porque a parcela é menor", "Price, because the instalment is lower", False, "A parcela é menor no começo porque devolve menos principal, e os juros incidem por mais tempo.", "The instalment is lower at first because it returns less principal, and interest applies for longer."),
            op("As duas pagam o mesmo, porque a taxa é igual, o prazo é igual e a dívida também", "Both pay the same total, because the rate, the term and the initial debt are the same", False, "Mesma taxa, saldos diferentes ao longo do tempo: juros diferentes.", "Same rate, different balances over time: different interest.")]},
        "pistas": [P("Os juros de cada mês dependem do saldo devedor.", "Each month's interest depends on the outstanding balance."),
                   P("Em qual tabela o saldo cai mais rápido no começo?", "In which table does the balance fall faster at first?"),
                   P("Exemplo resolvido: SAC devolve 10.000 por mês desde o início; a Price devolve uns 9.462 no mês 1. O saldo da SAC é sempre menor, e os juros também.", "Worked example: SAC repays 10,000 a month from the start; Price repays about 9,462 in month 1. The SAC balance is always lower, and so is the interest.")],
        "regra": P("A escolha entre SAC e Price é sobre o caixa: a SAC paga menos juros e pesa mais no começo; a Price distribui o peso e custa um pouco mais.", "Choosing SAC or Price is about cash: SAC pays less interest and weighs more at first; Price spreads the weight and costs a little more."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Uma parcela de R$ 11.200 tem R$ 1.200 de juros e R$ 10.000 de amortização. O que entra na DRE?", "An R$ 11,200 instalment has R$ 1,200 of interest and R$ 10,000 of repayment. What goes on the income statement?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Só os R$ 1.200 de juros", "Only the R$ 1,200 of interest", True, "Isso: a amortização reduz a dívida.", "Right: repayment reduces the debt."),
                     op("Os R$ 11.200", "The R$ 11,200", False, "A amortização não é despesa.", "Repayment isn't an expense.")]}}],
    "diario": P("Parcela = juros sobre o saldo + amortização; saldo novo = saldo − amortização. SAC: amortização constante, parcela caindo, menos juros no total. Price: parcela fixa = P × i ÷ (1 − (1 + i)^−n). Na DRE só os juros; a amortização sai do caixa e reduz a dívida.",
                "Instalment = interest on the balance + repayment; new balance = balance − repayment. SAC: constant repayment, falling instalment, less total interest. Price: fixed instalment = P × i ÷ (1 − (1 + i)^−n). Only interest goes on the income statement; repayment leaves cash and reduces debt."),
}

# ---------------------------------------------------------------------------------------------------
ALAV = (500000 - 140000) / 150000
assert abs(ALAV - 2.4) < 1e-9
assert 2.45 <= (500000 + 10000 - 140000) / 150000 <= 2.5 and (500000 + 16000 - 140000) / 150000 > 2.5
COBERTURA = 120000 / 40000
assert COBERTURA == 3

covenants = {
    "id": "equity-e-covenants", "mundo": "10", "quem": "vera",
    "titulo": P("Equity e covenants", "Equity and covenants"),
    "seo": {"slug": "covenants-divida-liquida-ebitda",
            "titulo": P("Covenants: dívida líquida/EBITDA", "Covenants: net debt to EBITDA"),
            "descricao": P("Aprenda o que são covenants, como calcular dívida líquida sobre EBITDA e cobertura de juros, quanto dá para tomar emprestado e quando usar equity.",
                           "Learn what covenants are, how to work out net debt to EBITDA and interest cover, how much you can borrow and when to use equity.")},
    "abertura": P("No fundo do Cofre da Tesouraria há uma balança de dois pratos: num deles, notas de banco; no outro, ações com o selo do Instituto Meridian. A Vera equilibra os dois: “Dinheiro emprestado é mais barato e mais exigente. Dinheiro dos sócios é mais paciente e mais caro. E o banco sempre escreve regras no contrato”.",
                  "At the back of the Treasury Vault there's a two-pan scale: on one, banknotes; on the other, shares stamped with the Meridian Institute seal. Vera balances them: “Borrowed money is cheaper and more demanding. Owners' money is more patient and more expensive. And the bank always writes rules into the contract”."),
    "licao": {
        "ideia": [P("Uma expansão se paga com **dívida** (juros e parcelas obrigatórios) ou com **equity**, o dinheiro dos sócios (sem parcela, mas eles passam a dividir o lucro). Quase sempre é uma mistura.",
                    "An expansion is funded with **debt** (mandatory interest and instalments) or **equity**, the owners' money (no instalment, but they then share the profit). It's almost always a mix."),
                  P("Os bancos protegem o empréstimo com **covenants**, limites no contrato. Os mais comuns: **dívida líquida ÷ EBITDA** abaixo de um teto e **cobertura de juros** (EBIT ÷ juros) acima de um piso. Estourar um covenant pode antecipar a dívida inteira.",
                    "Banks protect the loan with **covenants**, limits in the contract. The most common: **net debt ÷ EBITDA** below a ceiling and **interest cover** (EBIT ÷ interest) above a floor. Breaching a covenant can bring the whole debt forward.")],
        "termos": [
            termo("Dívida líquida", "Net debt", "Dívida total menos o caixa disponível.", "Total debt minus available cash.",
                  "O que você deve no cartão menos o que tem na conta.", "What you owe on the card minus what you have in the account.",
                  "R$ 500 mil de dívida − R$ 140 mil de caixa = R$ 360 mil.", "R$ 500k of debt − R$ 140k of cash = R$ 360k."),
            termo("EBITDA", "EBITDA", "Lucro antes de juros, impostos, depreciação e amortização: uma medida do que a operação gera.", "Earnings before interest, taxes, depreciation and amortisation: a measure of what operations generate.",
                  "Quanto sobra do seu salário antes da parcela do carro.", "How much is left of your salary before the car payment.",
                  "R$ 150 mil por ano na Rota Fresca.", "R$ 150k a year at Rota Fresca."),
            termo("Covenant", "Covenant", "Limite financeiro escrito no contrato de dívida.", "A financial limit written into the debt contract.",
                  "A regra do aluguel: nada de animais, ou o contrato acaba.", "The lease rule: no pets, or the contract ends.",
                  "Dívida líquida ÷ EBITDA ≤ 2,5 vezes.", "Net debt ÷ EBITDA ≤ 2.5 times."),
            termo("Cobertura de juros", "Interest cover", "Quantas vezes o lucro operacional (EBIT) paga os juros do ano.", "How many times operating profit (EBIT) pays the year's interest.",
                  "Quantas vezes seu salário cabe na parcela do empréstimo.", "How many times your salary covers the loan payment.",
                  "EBIT de 120 mil ÷ juros de 40 mil = 3 vezes.", "EBIT of 120k ÷ interest of 40k = 3 times."),
        ],
        "exemplo": {
            "contexto": P("Uma empresa tem **R$ 300 mil de dívida**, **R$ 60 mil de caixa** e **EBITDA de R$ 100 mil**. O covenant é de no máximo **3 vezes**.", "A company has **R$ 300k of debt**, **R$ 60k of cash** and **R$ 100k EBITDA**. The covenant is at most **3 times**."),
            "passos": [P("Dívida líquida = 300.000 − 60.000 = **R$ 240.000**.", "Net debt = 300,000 − 60,000 = **R$ 240,000**."),
                       P("Alavancagem = 240.000 ÷ 100.000 = **2,4 vezes**: dentro do limite.", "Leverage = 240,000 ÷ 100,000 = **2.4 times**: within the limit."),
                       P("Se o EBITDA cair para R$ 75 mil, vira 3,2 vezes: **estoura**, sem a dívida ter mudado.", "If EBITDA falls to R$ 75k, it becomes 3.2 times: **breached**, without debt having changed.")],
            "conclusao": P("Um covenant pode estourar pela operação, não só por dívida nova. Por isso o modelo testa o covenant em cenários ruins.", "A covenant can be breached by operations, not only by new debt. That's why the model tests the covenant in bad scenarios."),
        },
        "confira": {
            "pergunta": P("Dívida de R$ 200 mil, caixa de R$ 50 mil, EBITDA de R$ 75 mil. Dívida líquida ÷ EBITDA é…", "Debt R$ 200k, cash R$ 50k, EBITDA R$ 75k. Net debt ÷ EBITDA is…"),
            "opcoes": [op("2 vezes", "2 times", True, "Isso: (200 − 50) ÷ 75.", "Right: (200 − 50) ÷ 75."),
                       op("2,67 vezes", "2.67 times", False, "Isso é a dívida bruta. Tire o caixa antes.", "That's gross debt. Take cash off first."),
                       op("3,33 vezes", "3.33 times", False, "Você somou o caixa. Ele diminui a dívida líquida.", "You added cash. It reduces net debt.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("A Rota Fresca tem **R$ 500 mil de dívida**, **R$ 140 mil em caixa** e **EBITDA de R$ 150 mil** no ano. Qual a **dívida líquida ÷ EBITDA**?",
                           "Rota Fresca has **R$ 500k of debt**, **R$ 140k in cash** and **R$ 150k EBITDA** for the year. What is **net debt ÷ EBITDA**?")],
            "resposta": num(ALAV, 0.01, [(500000 / 150000, 0.01, "Essa é a dívida bruta. Tire o caixa antes de dividir.", "That's gross debt. Take cash off before dividing."),
                                         (640000 / 150000, 0.01, "O caixa diminui a dívida líquida, não aumenta.", "Cash reduces net debt, it doesn't increase it.")], casas=2, unidade=("vezes", "times")),
            "pistas": [P("Dívida líquida = dívida − caixa.", "Net debt = debt − cash."),
                       P("Depois divida pelo EBITDA.", "Then divide by EBITDA."),
                       P("Exemplo resolvido: (500.000 − 140.000) ÷ 150.000 = 2,4 vezes.", "Worked example: (500,000 − 140,000) ÷ 150,000 = 2.4 times.")],
            "regra": P("Alavancagem = (dívida − caixa) ÷ EBITDA: quantos anos de geração operacional pagariam a dívida líquida.", "Leverage = (debt − cash) ÷ EBITDA: how many years of operating generation would pay off net debt."),
        },
        {
            "quem": "tino",
            "pergunta": [P("O covenant é de **no máximo 2,5 vezes**. Quero pegar mais dívida para a reforma, que vai ser gasta toda em obras. Quanto dá?",
                           "The covenant is **at most 2.5 times**. I want to take more debt for the refit, which will all be spent on works. How much can we take?")],
            "previsao": {"pergunta": P("Com o EBITDA de R$ 150 mil, quanto de dívida nova cabe antes de chegar a 2,5 vezes?", "With R$ 150k EBITDA, how much new debt fits before reaching 2.5 times?"),
                         "opcoes": [P("Uns R$ 15 mil", "About R$ 15k"), P("Uns R$ 375 mil", "About R$ 375k"), P("Uns R$ 125 mil", "About R$ 125k")], "certa": 0,
                         "explica": P("O teto de dívida líquida é 2,5 × 150.000 = R$ 375 mil. A Rota Fresca já tem R$ 360 mil: sobram só R$ 15 mil de folga.",
                                      "The net-debt ceiling is 2.5 × 150,000 = R$ 375k. Rota Fresca already has R$ 360k: only R$ 15k of slack is left.")},
            "bancada": {"tipo": "planilha", "titulo": P("Covenant da Rota Fresca", "Rota Fresca's covenant"),
                        "instrucao": P("Mude **só a dívida nova** até a alavancagem ficar entre 2,45 e 2,50 vezes.", "Change **only the new debt** until leverage is between 2.45 and 2.50 times."),
                        "celulas": [cel("B2", "Dívida atual", "Current debt", 500000), cel("B3", "Caixa", "Cash", 140000), cel("B4", "EBITDA do ano", "EBITDA for the year", 150000),
                                    cel("B5", "Dívida nova (gasta na obra)", "New debt (spent on the works)", 0),
                                    cel("B6", "Dívida líquida", "Net debt", formula="=B2+B5-B3"),
                                    cel("B7", "Dívida líquida ÷ EBITDA", "Net debt ÷ EBITDA", formula="=B6/B4", fmt="num", un=("vezes", "times")),
                                    cel("B8", "Limite do covenant", "Covenant limit", 2.5, fmt="num", entrada=False, un=("vezes", "times")),
                                    cel("B9", "Folga até o limite", "Headroom to the limit", formula="=B8-B7", fmt="num", un=("vezes", "times"))],
                        "editaveis": ["B5"], "saida": "B7",
                        "meta": {"tipo": "alvo", "celula": "B7", "min": 2.45, "max": 2.5}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Cabem de R$ 7,5 mil a R$ 15 mil. Vale tomar a dívida até encostar no limite?", "Between R$ 7.5k and R$ 15k fits. Is it worth borrowing right up to the limit?"), "opcoes": [
                op("Não: sem folga, uma pequena queda do EBITDA estoura o covenant", "No: without headroom, a small drop in EBITDA breaches the covenant", True,
                   "Isso. Com 2,5 vezes, um EBITDA 2% menor já estoura. A reforma talvez precise de equity.", "Right. At 2.5 times, an EBITDA 2% lower already breaches it. The refit may need equity."),
                op("Sim: o limite é para ser usado", "Yes: the limit is there to be used", False, "O limite é o ponto de quebra, não a meta.", "The limit is the breaking point, not the target."),
                op("Sim, e se estourar é só pedir ao banco, que nesses casos sempre perdoa", "Yes, and if it's breached just ask the bank, which always forgives it in such cases", False, "Estourar pode antecipar a dívida inteira e encarecer a renegociação.", "A breach can bring the whole debt forward and make renegotiation expensive.")]},
            "pistas": [P("Teto de dívida líquida = 2,5 × EBITDA.", "Net-debt ceiling = 2.5 × EBITDA."),
                       P("Dívida nova máxima = teto − dívida líquida atual.", "Maximum new debt = ceiling − current net debt."),
                       P("Exemplo resolvido: 375.000 − 360.000 = 15.000; com 10.000, a alavancagem fica em 2,47 vezes. Digite 10000.", "Worked example: 375,000 − 360,000 = 15,000; with 10,000, leverage is 2.47 times. Type 10000.")],
            "regra": P("Capacidade de dívida = limite × EBITDA − dívida líquida atual. Modelo bom deixa folga e testa o covenant em cenário ruim.", "Debt capacity = limit × EBITDA − current net debt. A good model leaves headroom and tests the covenant in a bad scenario."),
        },
        {
            "quem": "fox",
            "pergunta": [P("O outro covenant pede **cobertura de juros** de pelo menos 2,5 vezes. O **EBIT** da Rota Fresca é **R$ 120 mil** e os **juros do ano** são **R$ 40 mil**. Qual a cobertura?",
                           "The other covenant requires **interest cover** of at least 2.5 times. Rota Fresca's **EBIT** is **R$ 120k** and the **year's interest** is **R$ 40k**. What is the cover?")],
            "resposta": num(COBERTURA, 0.01, [(1 / 3, 0.01, "Você inverteu: é o lucro operacional dividido pelos juros.", "You flipped it: it's operating profit divided by interest."),
                                              (80000, 1, "Isso é a diferença em reais. A cobertura é uma divisão.", "That's the difference in reais. Cover is a division.")], casas=2, unidade=("vezes", "times")),
            "pistas": [P("Quantas vezes os R$ 120 mil cabem nos R$ 40 mil de juros? Ou o contrário?", "How many times does R$ 120k contain the R$ 40k of interest?"),
                       P("Cobertura = EBIT ÷ juros.", "Cover = EBIT ÷ interest."),
                       P("Exemplo resolvido: 120.000 ÷ 40.000 = 3 vezes, acima do piso de 2,5.", "Worked example: 120,000 ÷ 40,000 = 3 times, above the 2.5 floor.")],
            "regra": P("Cobertura de juros = EBIT ÷ juros. Mostra se a operação aguenta o custo da dívida com sobra.", "Interest cover = EBIT ÷ interest. It shows whether operations bear the cost of debt with room to spare."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("O comitê pergunta: a expansão da Praça Aurora deveria ser paga com dívida ou com equity dos sócios?", "The committee asks: should the Praça Aurora expansion be paid with debt or the owners' equity?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("Depende: dívida é mais barata, mas exige parcelas e covenants; o modelo testa quanto de dívida o caixa aguenta em cenário ruim e o resto vem de equity", "It depends: debt is cheaper but demands instalments and covenants; the model tests how much debt cash can bear in a bad scenario and the rest comes from equity", True,
               "Isso. A resposta é condicional e vem dos números: capacidade de pagamento, folga de covenant e custo de cada fonte.", "Right. The answer is conditional and comes from the numbers: ability to pay, covenant headroom and the cost of each source."),
            op("Sempre dívida, porque é mais barata: o equity só entra quando o banco recusa, e nesse caso o melhor é tentar outro banco antes de chamar um sócio", "Always debt, because it's cheaper: equity only comes in when the bank refuses, and then it's best to try another bank before bringing in a partner", False, "Barata até o caixa não aguentar a parcela.", "Cheap until cash can't bear the instalment."),
            op("Sempre equity, porque não tem parcela", "Always equity, because there's no instalment", False, "Equity também tem custo: os sócios esperam retorno maior que o banco.", "Equity has a cost too: owners expect a higher return than the bank.")]},
        "pistas": [P("Quais as obrigações de cada fonte? E o custo?", "What are each source's obligations? And the cost?"),
                   P("Quanto de parcela o caixa da expansão aguenta, mesmo num mês ruim?", "How much instalment can the expansion's cash bear, even in a bad month?"),
                   P("Exemplo resolvido: dívida até onde o caixa e os covenants aguentam com folga; o restante, equity. A recomendação depende dos números.", "Worked example: debt up to what cash and covenants bear with headroom; the rest, equity. The recommendation depends on the numbers.")],
        "regra": P("Estrutura de capital é uma escolha condicional: dívida até a capacidade de pagamento com folga, equity para o resto.", "Capital structure is a conditional choice: debt up to the ability to pay with headroom, equity for the rest."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Covenant de 3 vezes dívida líquida ÷ EBITDA. A dívida não mudou, mas o EBITDA caiu 25%. O que pode acontecer?", "Covenant of 3 times net debt ÷ EBITDA. Debt didn't change, but EBITDA fell 25%. What can happen?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("A alavancagem sobe e pode estourar o covenant, mesmo sem dívida nova", "Leverage rises and can breach the covenant, even without new debt", True, "Isso: o denominador caiu.", "Right: the denominator fell."),
                     op("Nada: o covenant só olha o valor da dívida, e a dívida não mudou", "Nothing: the covenant only looks at the amount of debt, which didn't change", False, "Ele olha a dívida em relação ao EBITDA.", "It looks at debt relative to EBITDA.")]}}],
    "diario": P("Dívida é mais barata e exigente; equity é mais paciente e mais cara. Alavancagem = (dívida − caixa) ÷ EBITDA; cobertura = EBIT ÷ juros. Capacidade de dívida = limite × EBITDA − dívida líquida atual. Deixe folga e teste o covenant em cenário ruim.",
                "Debt is cheaper and demanding; equity is more patient and more expensive. Leverage = (debt − cash) ÷ EBITDA; cover = EBIT ÷ interest. Debt capacity = limit × EBITDA − current net debt. Leave headroom and test the covenant in a bad scenario."),
}

MUNDOS = [
    {"numero": "08", "nome": "Working Capital", "tema": P("Estoque, recebíveis, fornecedores e ciclo de caixa", "Inventory, receivables, payables and the cash cycle"),
     "resumo": P("Medir o dinheiro preso na operação e levar a variação do giro para o fluxo de caixa.", "Measure the money tied up in operations and carry the change in working capital into the cash flow."),
     "missoes": ["o-ciclo-de-caixa", "o-giro-no-fluxo-de-caixa"]},
    {"numero": "09", "nome": "Assets", "tema": P("CAPEX, depreciação, amortização e manutenção", "CAPEX, depreciation, amortisation and maintenance"),
     "resumo": P("Separar investimento de despesa e montar o calendário de ativos que fecha com o balanço.", "Separate investment from expense and build the asset schedule that matches the balance sheet."),
     "missoes": ["capex-e-depreciacao", "o-calendario-de-ativos"]},
    {"numero": "10", "nome": "Funding", "tema": P("Dívida, amortização, juros, equity e covenants", "Debt, repayment, interest, equity and covenants"),
     "resumo": P("Montar o cronograma da dívida, comparar SAC e Price e respeitar os covenants com folga.", "Build the debt schedule, compare SAC and Price and respect covenants with headroom."),
     "missoes": ["juros-e-amortizacao", "equity-e-covenants"]},
]
MISSOES = [ciclo, giro_mensal, capex, calendario, divida, covenants]
