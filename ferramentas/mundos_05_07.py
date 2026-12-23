"""Fox.fin · missões dos mundos 05 (Accounting), 06 (Revenue) e 07 (Costs).

Mesmo formato das missões de gerar_missoes.py. As contas conferidas com assert usam as mesmas
fórmulas da js/jogo/logica.js. Empresas e números são fictícios, para ensinar.
"""
from base_missoes import P, op, termo, cel, num, cats

DRE = cats(("d", "Entra no resultado (DRE) de março", "Goes into March's income statement"),
           ("n", "Não entra no resultado de março", "Not in March's income statement"))

# ===================================================================================================
# MUNDO 05 · ACCOUNTING
# ===================================================================================================
# Loja Ateliê Ponto: vendas de março 50.000, 60% a prazo (recebe em abril), custos pagos 35.000
LUCRO_ATELIE = 50000 - 35000
CAIXA_ATELIE = 50000 * (1 - 0.6) - 35000
assert LUCRO_ATELIE == 15000 and CAIXA_ATELIE == -15000
assert 50000 * (1 - 0.30) - 35000 == 0 and 50000 * (1 - 0.25) - 35000 == 2500

competencia = {
    "id": "lucro-nao-e-caixa", "mundo": "05", "quem": "fox",
    "titulo": P("Lucro não é caixa", "Profit is not cash"),
    "seo": {"slug": "regime-de-competencia-e-caixa",
            "titulo": P("Competência e caixa: aula grátis", "Accrual versus cash: free lesson"),
            "descricao": P("Entenda por que lucro não é caixa: regime de competência, DRE, vendas a prazo e receitas antecipadas, com a planilha de uma loja fictícia.",
                           "Understand why profit is not cash: accrual accounting, the income statement, credit sales and deferred revenue, with a fictional shop's sheet.")},
    "abertura": P("O Arquivo Contábil do Instituto Meridian cheira a papel e café. A Fox abre duas pastas sobre a mesa: “Esta é a DRE do Ateliê Ponto, com lucro de R$ 15 mil em março. Esta é o extrato do banco, com o caixa caindo R$ 15 mil no mesmo mês. As duas estão certas. Vamos descobrir por quê”.",
                  "The Meridian Institute's Accounting Archive smells of paper and coffee. Fox opens two folders on the desk: “This is Ateliê Ponto's income statement, with a R$ 15k profit in March. This is the bank statement, with cash falling R$ 15k in the same month. Both are right. Let's find out why”."),
    "licao": {
        "ideia": [P("A contabilidade conta a história da empresa em três demonstrações. A **DRE** mostra o resultado de um período (receitas menos despesas). O **balanço** é uma foto do que a empresa tem e deve numa data. A **DFC** mostra por onde o caixa entrou e saiu.",
                    "Accounting tells the company's story in three statements. The **income statement** shows the result of a period (revenue minus expenses). The **balance sheet** is a snapshot of what the company owns and owes on a date. The **cash flow statement** shows where cash came in and went out."),
                  P("A DRE segue o **regime de competência**: a venda conta no mês em que aconteceu, mesmo que o dinheiro chegue depois. O caixa só se mexe quando o dinheiro entra ou sai de verdade. Por isso **lucro não é caixa**.",
                    "The income statement follows **accrual accounting**: a sale counts in the month it happened, even if the money arrives later. Cash only moves when money really comes in or goes out. That's why **profit is not cash**.")],
        "termos": [
            termo("Regime de competência", "Accrual basis", "Receitas e despesas entram no período em que acontecem, não quando o dinheiro passa de mão.",
                  "Revenue and expenses go into the period in which they happen, not when the money changes hands.",
                  "A conta de luz de março é de março, mesmo paga em abril.", "March's electricity bill belongs to March, even if paid in April.",
                  "Uma venda de março no cartão em 30 dias é receita de março.", "A March sale on a 30-day card is March revenue."),
            termo("DRE", "Income statement", "Demonstração do resultado: receitas do período menos despesas do período, até o lucro.",
                  "Statement of results: the period's revenue minus the period's expenses, down to profit.",
                  "O resumo do mês: quanto ganhou e quanto gastou para ganhar.", "The month's summary: how much you earned and what it cost to earn it.",
                  "DRE de março do Ateliê: vendas 50 mil, custos 35 mil, lucro 15 mil.", "Ateliê's March statement: sales 50k, costs 35k, profit 15k."),
            termo("Contas a receber", "Accounts receivable", "Vendas já feitas cujo dinheiro ainda não chegou. Ficam no balanço como ativo.",
                  "Sales already made whose money hasn't arrived yet. They sit on the balance sheet as an asset.",
                  "O amigo que ficou de pagar a pizza na semana que vem.", "The friend who'll pay you back for the pizza next week.",
                  "R$ 30 mil vendidos a prazo em março, a receber em abril.", "R$ 30k sold on credit in March, to be received in April."),
            termo("DFC", "Cash flow statement", "Demonstração dos fluxos de caixa: de onde veio e para onde foi o dinheiro, separado em operação, investimento e financiamento.",
                  "Statement of cash flows: where the money came from and where it went, split into operating, investing and financing.",
                  "O extrato do banco, organizado por assunto.", "The bank statement, organised by subject.",
                  "Comprar um forno à vista sai do caixa em investimento, não na DRE.", "Buying an oven upfront leaves cash under investing, not the income statement."),
        ],
        "exemplo": {
            "contexto": P("Uma escola de idiomas recebe em janeiro a **anuidade de R$ 12.000** de um aluno, para aulas de janeiro a dezembro.",
                          "A language school receives a student's **R$ 12,000 annual fee** in January, for classes from January to December."),
            "passos": [P("**Caixa de janeiro:** entram R$ 12.000, porque o dinheiro chegou.", "**January cash:** R$ 12,000 comes in, because the money arrived."),
                       P("**Receita de janeiro (competência):** só R$ 1.000, a parte das aulas dadas no mês (12.000 ÷ 12).", "**January revenue (accrual):** only R$ 1,000, the share of classes given in the month (12,000 ÷ 12)."),
                       P("Os outros R$ 11.000 ficam no balanço como **receita antecipada**: a escola ainda deve as aulas.", "The other R$ 11,000 stays on the balance sheet as **deferred revenue**: the school still owes the classes.")],
            "conclusao": P("Caixa e resultado contam o mesmo fato em ritmos diferentes. Um modelo que confunde os dois mostra um janeiro rico e um resto de ano pobre que não existe.",
                           "Cash and profit tell the same fact at different paces. A model that confuses them shows a rich January and a poor rest of the year that don't exist."),
        },
        "confira": {
            "pergunta": P("Em março a loja vendeu R$ 10.000 no cartão, que paga em abril. A receita de março na DRE é…", "In March the shop sold R$ 10,000 on a card that pays in April. March revenue on the income statement is…"),
            "opcoes": [op("R$ 10.000", "R$ 10,000", True, "Isso: a venda aconteceu em março. O caixa entra em abril, mas a receita é de março.", "Right: the sale happened in March. Cash comes in April, but the revenue is March's."),
                       op("Zero, porque o dinheiro não entrou", "Zero, because the money didn't come in", False, "Esse é o olhar do caixa. A DRE segue a competência: conta quando a venda acontece.", "That's the cash view. The income statement follows accrual: it counts when the sale happens."),
                       op("R$ 10.000 em abril", "R$ 10,000 in April", False, "Em abril entra o dinheiro, não a receita.", "In April the money arrives, not the revenue.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Vamos separar os lançamentos de março do Ateliê. Quais entram no **resultado de março** pela competência?", "Let's sort Ateliê's March entries. Which go into **March's result** under accrual?")],
            "bancada": {"tipo": "classificar", "titulo": P("Lançamentos de março do Ateliê Ponto", "Ateliê Ponto's March entries"), "categorias": DRE, "itens": [
                {"texto": P("**Venda de março no cartão**, que só paga em abril", "**March sale on a card** that only pays in April"), "certa": "d",
                 "fb": P("A venda aconteceu em março: é receita de março, mesmo sem dinheiro.", "The sale happened in March: it's March revenue, even without the money.")},
                {"texto": P("**Recebimento em março** de uma venda feita em fevereiro", "**Money received in March** for a sale made in February"), "certa": "n",
                 "fb": P("Essa receita já foi de fevereiro. Em março só o caixa se mexe.", "That revenue already belonged to February. In March only cash moves.")},
                {"texto": P("**Salário de março**, pago no 5º dia útil de abril", "**March salary**, paid on April's 5th working day"), "certa": "d",
                 "fb": P("O trabalho foi feito em março: a despesa é de março.", "The work was done in March: the expense belongs to March.")},
                {"texto": P("**Compra de uma máquina de costura** de R$ 9.000, à vista", "**Buying a sewing machine** for R$ 9,000, upfront"), "certa": "n",
                 "fb": P("A máquina vira um ativo e é despesa aos poucos (depreciação), não de uma vez.", "The machine becomes an asset and is expensed little by little (depreciation), not all at once.")},
                {"texto": P("**Pagamento de R$ 5.000 do principal** de um empréstimo", "**Paying R$ 5,000 of a loan's principal**"), "certa": "n",
                 "fb": P("Devolver o principal reduz a dívida e o caixa, mas não é despesa. Só os juros vão para a DRE.", "Repaying principal reduces debt and cash, but it isn't an expense. Only interest goes to the income statement.")},
            ]},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Pergunte: o fato (venda, trabalho, consumo) aconteceu em março? Não importa quando o dinheiro passou.", "Ask: did the event (sale, work, consumption) happen in March? It doesn't matter when the money moved."),
                       P("Comprar um bem durável e devolver dinheiro emprestado não são gastos do mês: trocam uma coisa do balanço por outra.", "Buying a durable asset and repaying borrowed money aren't the month's expenses: they swap one balance-sheet item for another."),
                       P("Exemplo resolvido: venda de março a prazo e salário de março entram; recebimento de fevereiro, máquina e principal do empréstimo não entram.", "Worked example: the March credit sale and March salary go in; February's receipt, the machine and loan principal don't.")],
            "regra": P("A DRE conta o fato no período em que ele acontece. Comprar ativo e pagar principal de dívida mexem no caixa, não no resultado.", "The income statement counts the event in the period it happens. Buying assets and repaying principal move cash, not profit."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Fechei março do Ateliê: **lucro de R$ 15 mil**! Mas o gerente diz que a conta do banco caiu. Alguém pegou dinheiro do caixa?",
                           "I closed Ateliê's March: **R$ 15k profit**! But the manager says the bank balance fell. Did someone take money from the till?")],
            "previsao": {"pergunta": P("Vendas de R$ 50 mil, 60% a prazo para abril, e R$ 35 mil de custos pagos em março. O caixa de março…", "Sales of R$ 50k, 60% on credit to April, and R$ 35k of costs paid in March. March cash…"),
                         "opcoes": [P("Sobe R$ 15 mil, igual ao lucro", "Rises R$ 15k, same as profit"), P("Cai, mesmo com lucro", "Falls, even with a profit"), P("Fica igual", "Stays the same")], "certa": 1,
                         "explica": P("Entram só R$ 20 mil (os 40% à vista) e saem R$ 35 mil: o caixa cai R$ 15 mil. O lucro é o mesmo; o dinheiro dos outros 60% chega em abril.",
                                      "Only R$ 20k comes in (the 40% paid upfront) and R$ 35k goes out: cash falls R$ 15k. Profit is the same; the money for the other 60% arrives in April.")},
            "bancada": {"tipo": "planilha", "titulo": P("Março do Ateliê Ponto: resultado e caixa", "Ateliê Ponto's March: profit and cash"),
                        "instrucao": P("Mude **só a parte vendida a prazo** até o caixa de março ficar entre R$ 0 e R$ 2.500.", "Change **only the share sold on credit** until March cash is between R$ 0 and R$ 2,500."),
                        "celulas": [cel("B2", "Vendas de março", "March sales", 50000), cel("B3", "Parte vendida a prazo (recebe em abril)", "Share sold on credit (received in April)", 0.6, fmt="pct"),
                                    cel("B4", "Custos de março, pagos em março", "March costs, paid in March", 35000),
                                    cel("B5", "Lucro de março (competência)", "March profit (accrual)", formula="=B2-B4"),
                                    cel("B6", "Recebido em março", "Received in March", formula="=B2*(1-B3)"),
                                    cel("B7", "Variação do caixa em março", "Change in cash in March", formula="=B6-B4")],
                        "editaveis": ["B3"], "saida": "B7",
                        "meta": {"tipo": "alvo", "celula": "B7", "min": 0, "max": 2500}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Com 30% a prazo o caixa para de cair. E o lucro de março, o que aconteceu com ele?", "With 30% on credit cash stops falling. And March profit, what happened to it?"), "opcoes": [
                op("Continuou R$ 15 mil: o prazo muda quando o dinheiro chega, não o resultado", "It stayed at R$ 15k: credit terms change when the money arrives, not the result", True,
                   "Isso. Competência e caixa contam o mesmo mês de jeitos diferentes. Ninguém pegou dinheiro: ele está nas contas a receber.", "Right. Accrual and cash tell the same month in different ways. Nobody took money: it's in receivables."),
                op("Subiu para uns R$ 20 mil, porque entrou mais dinheiro no caixa durante o mês", "It rose to about R$ 20k, because more money came into the bank during the month", False, "Entrou mais dinheiro, mas as vendas e os custos de março são os mesmos.", "More money came in, but March's sales and costs are the same."),
                op("Caiu, porque vender a prazo é prejuízo", "It fell, because selling on credit is a loss", False, "Vender a prazo adia o dinheiro; o lucro não muda.", "Selling on credit delays the money; profit doesn't change.")]},
            "pistas": [P("Recebido em março = vendas × (1 − parte a prazo).", "Received in March = sales × (1 − credit share)."),
                       P("O caixa zera quando o recebido de março iguala os R$ 35 mil de custos.", "Cash breaks even when March receipts equal the R$ 35k of costs."),
                       P("Exemplo resolvido: 50.000 × (1 − 30%) = 35.000; 35.000 − 35.000 = 0. Digite 30 na parte a prazo.", "Worked example: 50,000 × (1 − 30%) = 35,000; 35,000 − 35,000 = 0. Type 30 in the credit share.")],
            "regra": P("Lucro positivo com caixa caindo é normal quando se vende a prazo. O modelo mostra os dois, lado a lado.", "A positive profit with falling cash is normal when selling on credit. The model shows both, side by side."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Voltando ao Ateliê com 60% a prazo: quanto fica em **contas a receber** no balanço de 31 de março?", "Back to Ateliê with 60% on credit: how much is in **accounts receivable** on the 31 March balance sheet?")],
            "resposta": num(30000, 0.5, [(20000, 0.5, "R$ 20 mil é o que entrou em março. A receber é o que ainda falta chegar.", "R$ 20k is what came in during March. Receivables are what has yet to arrive."),
                                         (50000, 0.5, "Essa é a venda inteira. Parte dela já virou caixa.", "That's the whole sale. Part of it already turned into cash.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Que parte das vendas ainda não virou dinheiro?", "What share of sales hasn't turned into money yet?"),
                       P("Vendas × parte a prazo.", "Sales × credit share."),
                       P("Exemplo resolvido: 50.000 × 60% = 30.000 a receber em abril.", "Worked example: 50,000 × 60% = 30,000 receivable in April.")],
            "regra": P("Venda feita e não recebida vira contas a receber no balanço. É a ponte entre o lucro e o caixa.", "A sale made but not received becomes accounts receivable on the balance sheet. It's the bridge between profit and cash."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: uma **escola de natação** recebe em janeiro um pacote de **R$ 4.800 por 6 meses** de aulas (janeiro a junho). Qual a **receita de janeiro** pela competência?",
                       "Committee case: a **swimming school** receives in January a package of **R$ 4,800 for 6 months** of classes (January to June). What is **January revenue** under accrual?")],
        "resposta": num(800, 0.5, [(4800, 0.5, "Esse é o caixa de janeiro. As aulas de fevereiro a junho ainda não foram dadas.", "That's January cash. The February to June classes haven't been given yet."),
                                   (400, 0.5, "Você dividiu por 12, mas o pacote cobre 6 meses.", "You divided by 12, but the package covers 6 months.")], casas=0, unidade=("R$", "R$")),
        "pistas": [P("A receita acompanha as aulas dadas, não o dinheiro recebido.", "Revenue follows the classes given, not the money received."),
                   P("Quantos meses o pacote cobre?", "How many months does the package cover?"),
                   P("Exemplo resolvido: 4.800 ÷ 6 = 800 por mês. Os outros 4.000 ficam como receita antecipada no balanço.", "Worked example: 4,800 ÷ 6 = 800 a month. The other 4,000 stays as deferred revenue on the balance sheet.")],
        "regra": P("Dinheiro recebido antes do serviço é uma obrigação (receita antecipada), que vira receita à medida que o serviço é entregue.", "Money received before the service is an obligation (deferred revenue), which becomes revenue as the service is delivered."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Uma empresa teve lucro em todos os meses do ano, mas o caixa terminou menor que no começo. Isso é possível?", "A company made a profit every month of the year, but cash ended lower than it started. Is that possible?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Sim: vendas a prazo, estoque e compras de ativos consomem caixa sem passar pela DRE", "Yes: credit sales, inventory and asset purchases consume cash without going through the income statement", True, "Isso: lucro e caixa andam em ritmos diferentes.", "Right: profit and cash move at different paces."),
                     op("Não: se tem lucro, o caixa sobe no mesmo valor; quando isso não acontece, a DRE está errada", "No: if there's profit, cash goes up by the same amount; when it doesn't, the income statement is wrong", False, "Lucro é competência; o caixa depende de quando o dinheiro entra e sai.", "Profit is accrual; cash depends on when money comes in and goes out.")]}}],
    "diario": P("A DRE segue a competência: o fato conta no mês em que acontece. O caixa só se mexe quando o dinheiro passa. Venda a prazo vira contas a receber; dinheiro adiantado vira receita antecipada. Comprar ativo e pagar principal de dívida não são despesa. Lucro não é caixa.",
                "The income statement follows accrual: the event counts in the month it happens. Cash only moves when money changes hands. A credit sale becomes receivables; money paid in advance becomes deferred revenue. Buying assets and repaying principal aren't expenses. Profit is not cash."),
}

# ---------------------------------------------------------------------------------------------------
# Padaria Trigal: balanço em 31/12
ATIVO_TRIGAL = 12000 + 9000 + 18000 + 41000
PPL_TRIGAL = 7000 + 25000 + 30000 + 18000
assert ATIVO_TRIGAL == PPL_TRIGAL == 80000
assert 12000 + 9000 + 1800 + 41000 - PPL_TRIGAL == -16200
CAIXA_FINAL_TRIGAL = 12000 + 15000 - 6000 - 10000
assert CAIXA_FINAL_TRIGAL == 11000

APL = cats(("a", "Ativo (o que a empresa tem ou vai receber)", "Asset (what the company owns or will receive)"),
           ("p", "Passivo (o que deve a terceiros)", "Liability (what it owes to others)"),
           ("l", "Patrimônio líquido (o que é dos sócios)", "Equity (what belongs to the owners)"))
TRES = cats(("r", "DRE (resultado do período)", "Income statement (period result)"),
            ("b", "Balanço (foto numa data)", "Balance sheet (snapshot on a date)"),
            ("f", "DFC (movimento do caixa)", "Cash flow statement (cash movement)"))

balanco = {
    "id": "o-balanco-fecha", "mundo": "05", "quem": "vera",
    "titulo": P("O balanço que fecha", "The balance sheet that balances"),
    "seo": {"slug": "balanco-patrimonial-ativo-passivo",
            "titulo": P("Balanço patrimonial: ativo, passivo e PL", "Balance sheet: assets, liabilities, equity"),
            "descricao": P("Aprenda a ler e fechar um balanço: ativo = passivo + patrimônio líquido, reconciliação do caixa e as três demonstrações, numa padaria fictícia.",
                           "Learn to read and balance a balance sheet: assets = liabilities + equity, cash reconciliation and the three statements, in a fictional bakery.")},
    "abertura": P("No fundo do Arquivo Contábil fica um cofre antigo com uma plaqueta: “Ativo = Passivo + PL”. A Vera bate na porta de ferro: “Todo balanço que passa por esta sala tem que fechar. Quando não fecha, alguém digitou errado, e é a gente que acha”.",
                  "At the back of the Accounting Archive stands an old safe with a small plate: “Assets = Liabilities + Equity”. Vera knocks on the iron door: “Every balance sheet that comes through this room has to balance. When it doesn't, someone mistyped, and we're the ones who find it”."),
    "licao": {
        "ideia": [P("O **balanço** mostra, numa data, de um lado o que a empresa **tem** (ativos) e do outro **de onde veio o dinheiro** para ter isso: de terceiros (passivos) ou dos sócios (patrimônio líquido).",
                    "The **balance sheet** shows, on a date, on one side what the company **owns** (assets) and on the other **where the money to own it came from**: from others (liabilities) or from the owners (equity)."),
                  P("Por isso ele sempre fecha: **ativo = passivo + patrimônio líquido**. Num modelo, essa igualdade vira uma **checagem** que deve dar zero em todos os meses.",
                    "That's why it always balances: **assets = liabilities + equity**. In a model, that equality becomes a **check** that must be zero every month.")],
        "termos": [
            termo("Ativo", "Asset", "Recursos da empresa: caixa, contas a receber, estoque, máquinas.", "The company's resources: cash, receivables, inventory, machines.",
                  "Sua bicicleta, o dinheiro na carteira e o que um amigo te deve.", "Your bike, the cash in your wallet and what a friend owes you.",
                  "A Padaria Trigal tem R$ 41 mil em fornos e balcões.", "Padaria Trigal has R$ 41k in ovens and counters."),
            termo("Passivo", "Liability", "Obrigações com terceiros: fornecedores, empréstimos, salários a pagar.", "Obligations to others: suppliers, loans, salaries payable.",
                  "A fatura do cartão que vence mês que vem.", "The credit card bill due next month.",
                  "R$ 25 mil de empréstimo bancário.", "A R$ 25k bank loan."),
            termo("Patrimônio líquido", "Equity", "A parte dos sócios: o capital que puseram mais os lucros que ficaram na empresa.", "The owners' part: the capital they put in plus the profits kept in the company.",
                  "O que sobra se você vender tudo o que tem e pagar tudo o que deve.", "What's left if you sell everything you own and pay everything you owe.",
                  "Capital de R$ 30 mil e lucros acumulados de R$ 18 mil.", "R$ 30k of capital and R$ 18k of retained earnings."),
            termo("Reconciliação do caixa", "Cash reconciliation", "Explicar o caixa final a partir do inicial: lucro, ajustes do que não é dinheiro e investimentos.",
                  "Explaining closing cash from opening cash: profit, adjustments for non-cash items and investments.",
                  "Conferir o extrato do mês com as suas anotações de gastos.", "Checking the month's statement against your spending notes.",
                  "Inicial 12 mil + lucro 15 mil − clientes 6 mil − forno 10 mil = 11 mil.", "Opening 12k + profit 15k − receivables 6k − oven 10k = 11k."),
        ],
        "exemplo": {
            "contexto": P("Uma loja começa com **R$ 50 mil dos sócios** em caixa e pega **R$ 20 mil emprestados**. Depois compra **R$ 30 mil de equipamento**.",
                          "A shop starts with **R$ 50k from the owners** in cash and borrows **R$ 20k**. Then it buys **R$ 30k of equipment**."),
            "passos": [P("Antes da compra: ativo = caixa de 70 mil; passivo = 20 mil; PL = 50 mil. 70 = 20 + 50.", "Before the purchase: assets = 70k cash; liabilities = 20k; equity = 50k. 70 = 20 + 50."),
                       P("A compra troca caixa por equipamento: ativo = 40 mil de caixa + 30 mil de equipamento = 70 mil.", "The purchase swaps cash for equipment: assets = 40k cash + 30k equipment = 70k."),
                       P("O lado direito não mudou: 70 = 20 + 50. **Fecha**.", "The right side didn't change: 70 = 20 + 50. **It balances**.")],
            "conclusao": P("Toda transação mexe nos dois lados ou troca coisas do mesmo lado. Se a checagem não der zero, faltou registrar uma das pontas.", "Every transaction moves both sides or swaps items on the same side. If the check isn't zero, one end wasn't recorded."),
        },
        "confira": {
            "pergunta": P("Ativo de R$ 100 mil e passivo de R$ 60 mil. Qual o patrimônio líquido?", "Assets of R$ 100k and liabilities of R$ 60k. What is equity?"),
            "opcoes": [op("R$ 40 mil", "R$ 40k", True, "Isso: 100 = 60 + PL, então PL = 40.", "Right: 100 = 60 + equity, so equity = 40."),
                       op("R$ 160 mil", "R$ 160k", False, "Você somou. O PL é o que sobra do ativo depois do passivo.", "You added. Equity is what's left of assets after liabilities."),
                       op("Não dá para saber", "Can't tell", False, "Dá: o balanço sempre fecha, então PL = ativo − passivo.", "You can: the balance sheet always balances, so equity = assets − liabilities.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("Primeiro, os nomes da gaveta. Em que lado do balanço fica cada item da Padaria Trigal?", "First, the drawer labels. Which side of the balance sheet does each Padaria Trigal item go on?")],
            "bancada": {"tipo": "classificar", "titulo": P("Balanço da Padaria Trigal", "Padaria Trigal's balance sheet"), "categorias": APL, "itens": [
                {"texto": P("**Caixa e banco**", "**Cash and bank**"), "certa": "a", "fb": P("Dinheiro da empresa é ativo.", "The company's money is an asset.")},
                {"texto": P("**Estoque** de farinha e embalagens", "Flour and packaging **inventory**"), "certa": "a", "fb": P("Estoque é um recurso que vai virar venda: ativo.", "Inventory is a resource that will become sales: an asset.")},
                {"texto": P("**Fornecedores a pagar**", "**Payables to suppliers**"), "certa": "p", "fb": P("É uma dívida com terceiros: passivo.", "It's a debt to others: a liability.")},
                {"texto": P("**Empréstimo** do banco", "Bank **loan**"), "certa": "p", "fb": P("Dinheiro de terceiros que precisa voltar: passivo.", "Others' money that must go back: a liability.")},
                {"texto": P("**Capital** que os sócios puseram", "**Capital** the owners put in"), "certa": "l", "fb": P("É dinheiro dos donos: patrimônio líquido.", "It's the owners' money: equity.")},
                {"texto": P("**Lucros acumulados** que ficaram na padaria", "**Retained earnings** kept in the bakery"), "certa": "l", "fb": P("Lucro não distribuído pertence aos sócios: patrimônio líquido.", "Undistributed profit belongs to the owners: equity.")},
            ]},
            "resposta": {"tipo": "meta"},
            "pistas": [P("A empresa tem ou deve? Se deve, a quem: a terceiros ou aos donos?", "Does the company own it or owe it? If it owes, to whom: others or the owners?"),
                       P("Tudo o que vem dos sócios, inclusive o lucro que eles deixaram, é patrimônio líquido.", "Everything from the owners, including profit they left in, is equity."),
                       P("Exemplo resolvido: caixa e estoque = ativo; fornecedores e empréstimo = passivo; capital e lucros acumulados = patrimônio líquido.", "Worked example: cash and inventory = assets; suppliers and loan = liabilities; capital and retained earnings = equity.")],
            "regra": P("Ativo é o que a empresa tem; passivo, o que deve a terceiros; patrimônio líquido, o que é dos sócios.", "Assets are what the company owns; liabilities, what it owes others; equity, what belongs to the owners."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Montei o balanço da Trigal no modelo, mas a checagem acendeu. Juro que copiei do contador!", "I built Trigal's balance sheet in the model, but the check lit up. I swear I copied it from the accountant!")],
            "dados": {"legenda": P("Balanço do contador · Padaria Trigal, 31/12, em R$", "Accountant's balance sheet · Padaria Trigal, 31 Dec, in R$"),
                      "colunas": [P("conta", "account"), P("valor (R$)", "amount (R$)")],
                      "linhas": [[P("caixa", "cash"), 12000], [P("clientes a receber", "receivables"), 9000], [P("estoque", "inventory"), 18000], [P("equipamentos", "equipment"), 41000],
                                 [P("fornecedores", "suppliers"), 7000], [P("empréstimo", "loan"), 25000], [P("capital", "capital"), 30000], [P("lucros acumulados", "retained earnings"), 18000]]},
            "previsao": {"pergunta": P("A checagem mostra **−16.200**. Qual entrada você suspeita?", "The check shows **−16,200**. Which input do you suspect?"),
                         "opcoes": [P("Uma do ativo, digitada a menos", "An asset, typed too low"), P("Uma do passivo, digitada a mais", "A liability, typed too high"), P("A fórmula da checagem", "The check formula")], "certa": 0,
                         "explica": P("Ativo − (passivo + PL) negativo quer dizer ativo pequeno demais (ou o outro lado grande demais). 16.200 é exatamente 18.000 − 1.800: um zero sumiu no estoque.",
                                      "Assets − (liabilities + equity) negative means assets too small (or the other side too large). 16,200 is exactly 18,000 − 1,800: a zero went missing in inventory.")},
            "bancada": {"tipo": "planilha", "titulo": P("Balanço da Padaria Trigal no modelo", "Padaria Trigal's balance sheet in the model"),
                        "instrucao": P("Compare com o documento e corrija a entrada errada até a checagem dar zero.", "Compare with the document and fix the wrong input until the check shows zero."),
                        "celulas": [cel("B2", "Caixa", "Cash", 12000), cel("B3", "Clientes a receber", "Receivables", 9000), cel("B4", "Estoque", "Inventory", 1800),
                                    cel("B5", "Equipamentos", "Equipment", 41000), cel("B6", "Ativo total", "Total assets", formula="=SUM(B2:B5)"),
                                    cel("B7", "Fornecedores", "Suppliers", 7000), cel("B8", "Empréstimo", "Loan", 25000), cel("B9", "Capital", "Capital", 30000),
                                    cel("B10", "Lucros acumulados", "Retained earnings", 18000), cel("B11", "Passivo + PL", "Liabilities + equity", formula="=SUM(B7:B10)"),
                                    cel("B12", "Checagem: ativo − (passivo + PL)", "Check: assets − (liabilities + equity)", formula="=B6-B11", check=True)],
                        "meta": {"tipo": "checks", "valores": {"B4": 18000}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Compare linha a linha com o documento do contador.", "Compare line by line with the accountant's document."),
                       P("A diferença de 16.200 é 18.000 − 1.800.", "The 16,200 gap is 18,000 − 1,800."),
                       P("Exemplo resolvido: o estoque está 1.800 no modelo e 18.000 no documento. Corrija B4 para 18.000: ativo e passivo + PL ficam em 80.000.", "Worked example: inventory is 1,800 in the model and 18,000 in the document. Fix B4 to 18,000: assets and liabilities + equity both reach 80,000.")],
            "concluir": P("Ativo de R$ 80 mil = passivo de R$ 32 mil + PL de R$ 48 mil. Fecha.", "Assets of R$ 80k = liabilities of R$ 32k + equity of R$ 48k. It balances."),
            "regra": P("Todo modelo com balanço tem a checagem ativo − (passivo + PL) = 0. O tamanho da diferença costuma apontar o erro.", "Every model with a balance sheet has the check assets − (liabilities + equity) = 0. The size of the gap often points to the mistake."),
        },
        {
            "quem": "fox",
            "pergunta": [P("Agora o caixa do ano seguinte. A Trigal começou com **R$ 12 mil**, teve **lucro de R$ 15 mil**, os **clientes a receber aumentaram R$ 6 mil** e ela **comprou um forno de R$ 10 mil** à vista. Qual o **caixa final**?",
                           "Now the next year's cash. Trigal started with **R$ 12k**, made a **R$ 15k profit**, **receivables rose R$ 6k** and it **bought a R$ 10k oven** upfront. What is **closing cash**?")],
            "resposta": num(CAIXA_FINAL_TRIGAL, 0.5, [(27000, 0.5, "Você somou só o lucro. Parte dele ficou com os clientes e o forno saiu do caixa.", "You only added profit. Part of it stayed with customers and the oven left cash."),
                                                      (21000, 0.5, "Faltou o forno: ele sai do caixa, mesmo sem passar pela DRE.", "The oven is missing: it leaves cash, even without going through the income statement."),
                                                      (17000, 0.5, "Faltou o aumento dos clientes: venda não recebida não virou dinheiro.", "The rise in receivables is missing: sales not received didn't become money.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Comece do caixa inicial e some o lucro.", "Start from opening cash and add profit."),
                       P("Clientes a receber subiram: parte do lucro ainda não virou dinheiro. O forno saiu do caixa.", "Receivables rose: part of profit hasn't become money yet. The oven left cash."),
                       P("Exemplo resolvido: 12.000 + 15.000 − 6.000 − 10.000 = 11.000.", "Worked example: 12,000 + 15,000 − 6,000 − 10,000 = 11,000.")],
            "regra": P("Caixa final = caixa inicial + lucro − aumento do que ficou para receber − investimentos (± financiamentos). Essa ponte é a DFC.", "Closing cash = opening cash + profit − increase in what's still to be received − investments (± financing). That bridge is the cash flow statement."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("O comitê quer saber se você sabe onde procurar cada número de uma empresa nova. Em qual demonstração está cada um?", "The committee wants to know if you know where to look for each number in a new company. Which statement holds each one?")],
        "bancada": {"tipo": "classificar", "titulo": P("Onde está cada número", "Where each number lives"), "categorias": TRES, "itens": [
            {"texto": P("**Receita do ano**", "**Revenue for the year**"), "certa": "r", "fb": P("Receita é resultado de um período: DRE.", "Revenue is a period result: income statement.")},
            {"texto": P("**Despesa de juros do ano**", "**Interest expense for the year**"), "certa": "r", "fb": P("Juros são custo do período: DRE.", "Interest is a period cost: income statement.")},
            {"texto": P("**Saldo de caixa em 31/12**", "**Cash balance on 31 Dec**"), "certa": "b", "fb": P("Saldo numa data é foto: balanço.", "A balance on a date is a snapshot: balance sheet.")},
            {"texto": P("**Dívida total em 31/12**", "**Total debt on 31 Dec**"), "certa": "b", "fb": P("O que se deve numa data: balanço.", "What's owed on a date: balance sheet.")},
            {"texto": P("**Dinheiro pago por máquinas no ano**", "**Money paid for machines in the year**"), "certa": "f", "fb": P("Saída de caixa para investir: DFC, em investimento.", "Cash out to invest: cash flow statement, under investing.")},
        ]},
        "resposta": {"tipo": "meta"},
        "pistas": [P("É um movimento do período, uma foto numa data ou dinheiro que passou?", "Is it a movement over the period, a snapshot on a date or money that moved?"),
                   P("Compra de máquinas não é despesa do ano: aparece como saída de caixa.", "Buying machines isn't the year's expense: it shows up as cash out."),
                   P("Exemplo resolvido: receita e juros = DRE; caixa e dívida em 31/12 = balanço; dinheiro pago por máquinas = DFC.", "Worked example: revenue and interest = income statement; cash and debt on 31 Dec = balance sheet; money paid for machines = cash flow statement.")],
        "regra": P("DRE é o filme do resultado; balanço é a foto numa data; DFC é o filme do dinheiro.", "The income statement is the film of the result; the balance sheet is the snapshot on a date; the cash flow statement is the film of the money."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("A empresa comprou R$ 10.000 de equipamento à vista. O lucro do mês cai R$ 10.000?", "The company bought R$ 10,000 of equipment upfront. Does the month's profit fall R$ 10,000?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Não: o equipamento vira ativo e vai para a DRE aos poucos, pela depreciação", "No: the equipment becomes an asset and reaches the income statement little by little, through depreciation", True, "Isso: o caixa cai 10.000 agora; o lucro sente aos poucos.", "Right: cash falls 10,000 now; profit feels it gradually."),
                     op("Sim: todo gasto é despesa no mês em que o dinheiro sai, qualquer que seja a compra", "Yes: every outlay is an expense in the month the money leaves, whatever is being bought and for how long", False, "Comprar um bem durável troca caixa por ativo. A despesa vem com o uso.", "Buying a durable asset swaps cash for an asset. The expense comes with use.")]}}],
    "diario": P("Ativo = passivo + patrimônio líquido, sempre; no modelo, uma checagem que dá zero. A diferença costuma apontar o erro. Caixa final = inicial + lucro − aumento de recebíveis e estoque − investimentos ± financiamentos. DRE é filme do resultado, balanço é foto, DFC é filme do dinheiro.",
                "Assets = liabilities + equity, always; in the model, a check that comes to zero. The gap often points to the mistake. Closing cash = opening + profit − increase in receivables and inventory − investments ± financing. Income statement is the film of the result, balance sheet the snapshot, cash flow statement the film of the money."),
}

# ===================================================================================================
# MUNDO 06 · REVENUE
# ===================================================================================================
# Praça Aurora (praça de alimentação): 40.000 visitantes/mês, conversão 25%, tíquete 32
REC_AURORA = 40000 * 0.25 * 32
assert REC_AURORA == 320000
PRECO_MEDIO = 30 * 0.7 + 12 * 0.3
assert abs(PRECO_MEDIO - 24.6) < 1e-9
assert 12 + 18 * 0.78 >= 26 and 12 + 18 * 0.80 <= 26.5 and 12 + 18 * 0.77 < 26
DEZ = 3600000 / 12 * 1.5
assert DEZ == 450000
PRECO_VOL = (1.10 * 0.95 - 1) * 100
assert abs(PRECO_VOL - 4.5) < 1e-9

volume_preco = {
    "id": "volume-vezes-preco", "mundo": "06", "quem": "fox",
    "titulo": P("Volume vezes preço", "Volume times price"),
    "seo": {"slug": "como-projetar-receita",
            "titulo": P("Como projetar receita: volume × preço", "How to project revenue: volume × price"),
            "descricao": P("Aprenda a projetar receita com visitantes, conversão e tíquete, preço médio ponderado pelo mix e índice de sazonalidade, numa planilha fictícia.",
                           "Learn to project revenue from visitors, conversion and ticket size, with a mix-weighted average price and a seasonality index, in a fictional sheet.")},
    "abertura": P("A Sala das Vendas tem um painel enorme com a planta da Praça Aurora, a praça de alimentação que o Instituto Meridian estuda há meses. A Fox aponta as catracas: “Receita não cai do céu. Ela é gente que passa, gente que compra e quanto cada um gasta”.",
                  "The Sales Room has a huge board with the floor plan of Praça Aurora, the food court the Meridian Institute has been studying for months. Fox points to the turnstiles: “Revenue doesn't fall from the sky. It's people walking by, people buying and how much each one spends”."),
    "licao": {
        "ideia": [P("Uma projeção de receita boa é feita de **motores**: quantas pessoas passam (volume), quantas compram (conversão) e quanto cada uma gasta (tíquete). **Receita = volume × conversão × tíquete**.",
                    "A good revenue projection is made of **drivers**: how many people walk by (volume), how many buy (conversion) and how much each spends (ticket). **Revenue = volume × conversion × ticket**."),
                  P("Quando há produtos diferentes, o preço médio é **ponderado pelo mix**. E os meses não são iguais: um **índice de sazonalidade** diz quanto cada mês vende em relação à média.",
                    "When there are different products, the average price is **weighted by the mix**. And months aren't equal: a **seasonality index** says how much each month sells compared with the average.")],
        "termos": [
            termo("Conversão", "Conversion", "A parte dos visitantes que compra alguma coisa.", "The share of visitors who buy something.",
                  "De cada 10 pessoas que entram na loja, 3 levam algo: 30%.", "Of every 10 people who enter the shop, 3 buy something: 30%.",
                  "25% dos 40 mil visitantes da Praça Aurora fazem um pedido.", "25% of Praça Aurora's 40k visitors place an order."),
            termo("Tíquete médio", "Average ticket", "Quanto, em média, cada compra deixa no caixa.", "How much, on average, each purchase leaves at the till.",
                  "A conta média de uma mesa no restaurante.", "A restaurant table's average bill.",
                  "R$ 32 por pedido na praça de alimentação.", "R$ 32 per order at the food court."),
            termo("Mix", "Mix", "A proporção de cada produto nas vendas. Muda o preço médio.", "The share of each product in sales. It changes the average price.",
                  "Numa sorveteria, quantos pedem casquinha e quantos pedem taça.", "At an ice-cream shop, how many order a cone and how many a sundae.",
                  "70% lanches de R$ 30 e 30% sobremesas de R$ 12.", "70% meals at R$ 30 and 30% desserts at R$ 12."),
            termo("Índice de sazonalidade", "Seasonality index", "Quanto um mês vende em relação à média do ano (média = 1).", "How much a month sells compared with the year's average (average = 1).",
                  "Dezembro no shopping vende mais; fevereiro, menos.", "December at the mall sells more; February, less.",
                  "Índice 1,5 em dezembro: 50% acima de um mês médio.", "Index 1.5 in December: 50% above an average month."),
        ],
        "exemplo": {
            "contexto": P("Uma sorveteria recebe **8.000 visitantes por mês**, converte **30%** e tem tíquete de **R$ 15**.", "An ice-cream shop gets **8,000 visitors a month**, converts **30%** and has a **R$ 15** ticket."),
            "passos": [P("Pedidos = 8.000 × 30% = **2.400**.", "Orders = 8,000 × 30% = **2,400**."),
                       P("Receita = 2.400 × 15 = **R$ 36.000 por mês**.", "Revenue = 2,400 × 15 = **R$ 36,000 a month**."),
                       P("Em janeiro, com índice **1,4**, a receita esperada é 36.000 × 1,4 = **R$ 50.400**.", "In January, with an index of **1.4**, expected revenue is 36,000 × 1.4 = **R$ 50,400**.")],
            "conclusao": P("Cada motor é uma premissa que alguém pode justificar e testar. “Receita de R$ 36 mil” sozinha não pode.", "Each driver is an assumption someone can justify and test. “R$ 36k revenue” on its own can't be."),
        },
        "confira": {
            "pergunta": P("1.000 visitantes, conversão de 20% e tíquete de R$ 50. A receita é…", "1,000 visitors, 20% conversion and a R$ 50 ticket. Revenue is…"),
            "opcoes": [op("R$ 10.000", "R$ 10,000", True, "Isso: 1.000 × 20% = 200 pedidos × 50.", "Right: 1,000 × 20% = 200 orders × 50."),
                       op("R$ 50.000", "R$ 50,000", False, "Assim todo visitante compraria. Só 20% compram.", "That way every visitor would buy. Only 20% do."),
                       op("R$ 200", "R$ 200", False, "200 são os pedidos. Falta multiplicar pelo tíquete.", "200 is the number of orders. You still need to multiply by the ticket.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("A Praça Aurora recebe **40.000 visitantes por mês**, **25%** fazem pedido e o **tíquete médio é R$ 32**. Qual a **receita mensal**?",
                           "Praça Aurora gets **40,000 visitors a month**, **25%** place an order and the **average ticket is R$ 32**. What is **monthly revenue**?")],
            "resposta": num(REC_AURORA, 0.5, [(1280000, 0.5, "Assim todos os visitantes comprariam. Aplique a conversão de 25%.", "That way every visitor would buy. Apply the 25% conversion."),
                                              (10000, 0.5, "10.000 são os pedidos. Multiplique pelo tíquete.", "10,000 is the number of orders. Multiply by the ticket.")], casas=0, unidade=("R$ por mês", "R$ per month")),
            "pistas": [P("Primeiro os pedidos: visitantes × conversão.", "First the orders: visitors × conversion."),
                       P("Depois, pedidos × tíquete.", "Then, orders × ticket."),
                       P("Exemplo resolvido: 40.000 × 25% = 10.000 pedidos; 10.000 × 32 = R$ 320.000.", "Worked example: 40,000 × 25% = 10,000 orders; 10,000 × 32 = R$ 320,000.")],
            "regra": P("Receita = volume × conversão × tíquete. Cada motor fica numa entrada própria, com fonte.", "Revenue = volume × conversion × ticket. Each driver has its own input, with a source."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Para o quiosque de lanches da Praça, fiz a média dos preços: lanche R$ 30, sobremesa R$ 12, média **R$ 21**. Ficou simples!",
                           "For the food court's snack kiosk, I averaged the prices: meal R$ 30, dessert R$ 12, average **R$ 21**. Nice and simple!")],
            "previsao": {"pergunta": P("Se 70% dos pedidos são lanches, o preço médio de verdade é…", "If 70% of orders are meals, the real average price is…"),
                         "opcoes": [P("R$ 21, a média simples", "R$ 21, the simple average"), P("Mais que R$ 21", "More than R$ 21"), P("Menos que R$ 21", "Less than R$ 21")], "certa": 1,
                         "explica": P("O lanche, mais caro, pesa 70%. A média ponderada é 30 × 0,7 + 12 × 0,3 = R$ 24,60.",
                                      "The pricier meal weighs 70%. The weighted average is 30 × 0.7 + 12 × 0.3 = R$ 24.60.")},
            "bancada": {"tipo": "planilha", "titulo": P("Mix do quiosque da Praça Aurora", "Praça Aurora kiosk mix"),
                        "instrucao": P("O dono quer preço médio de pelo menos R$ 26 sem mudar os preços. Mude **só a parte de lanches** até o preço médio ficar entre R$ 26,00 e R$ 26,50.",
                                       "The owner wants an average price of at least R$ 26 without changing prices. Change **only the meal share** until the average price is between R$ 26.00 and R$ 26.50."),
                        "celulas": [cel("B2", "Pedidos por mês", "Orders per month", 10000, fmt="int"), cel("B3", "Preço do lanche", "Meal price", 30),
                                    cel("B4", "Preço da sobremesa", "Dessert price", 12), cel("B5", "Parte de lanches no mix", "Meal share of the mix", 0.7, fmt="pct"),
                                    cel("B6", "Preço médio ponderado", "Weighted average price", formula="=B3*B5+B4*(1-B5)"),
                                    cel("B7", "Receita do mês", "Monthly revenue", formula="=B2*B6")],
                        "editaveis": ["B5"], "saida": "B6",
                        "meta": {"tipo": "alvo", "celula": "B6", "min": 26, "max": 26.5}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Por que a média simples do Tino (R$ 21) erra a receita?", "Why does Tino's simple average (R$ 21) get revenue wrong?"), "opcoes": [
                op("Ela dá o mesmo peso aos dois produtos, mas se vendem quantidades diferentes de cada um", "It gives both products the same weight, but different quantities of each are sold", True,
                   "Isso: o preço médio depende do mix. Mudar o mix muda a receita, mesmo com os mesmos preços.", "Right: the average price depends on the mix. Changing the mix changes revenue, even with the same prices."),
                op("Porque devia usar o preço mais alto", "Because it should use the highest price", False, "Usar só o lanche ignora as sobremesas vendidas.", "Using only the meal ignores the desserts sold."),
                op("Não erra: média é média, e a diferença que apareceu vem do arredondamento dos preços", "It's not wrong: an average is an average, and the gap you saw comes from rounding the prices", False, "Com 70% de lanches, a receita real é 17% maior que a do Tino.", "With 70% meals, real revenue is 17% higher than Tino's.")]},
            "pistas": [P("Preço médio = preço do lanche × parte de lanches + preço da sobremesa × o resto.", "Average price = meal price × meal share + dessert price × the rest."),
                       P("Cada ponto a mais de lanches soma 18 × 1% = R$ 0,18 ao preço médio.", "Each extra point of meals adds 18 × 1% = R$ 0.18 to the average price."),
                       P("Exemplo resolvido: com 78% de lanches, 30 × 0,78 + 12 × 0,22 = R$ 26,04. Digite 78.", "Worked example: with 78% meals, 30 × 0.78 + 12 × 0.22 = R$ 26.04. Type 78.")],
            "regra": P("Preço médio se pondera pelo mix. Uma mudança no mix mexe na receita mesmo sem mexer em preço.", "The average price is weighted by the mix. A change in mix moves revenue even without touching prices."),
        },
        {
            "quem": "vera",
            "pergunta": [P("A receita anual da Praça Aurora é **R$ 3,6 milhões**, e dezembro tem **índice de sazonalidade 1,5**. Qual a **receita de dezembro**?",
                           "Praça Aurora's annual revenue is **R$ 3.6 million**, and December has a **seasonality index of 1.5**. What is **December revenue**?")],
            "resposta": num(DEZ, 0.5, [(300000, 0.5, "Esse é um mês médio. Dezembro vende 50% acima dele.", "That's an average month. December sells 50% above it."),
                                       (5400000, 0.5, "Você aplicou o índice ao ano. Primeiro ache o mês médio.", "You applied the index to the year. Find the average month first.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("O índice compara com um mês médio. Quanto é um mês médio?", "The index compares with an average month. How much is an average month?"),
                       P("Mês médio = anual ÷ 12; depois × índice.", "Average month = annual ÷ 12; then × index."),
                       P("Exemplo resolvido: 3.600.000 ÷ 12 = 300.000; × 1,5 = R$ 450.000.", "Worked example: 3,600,000 ÷ 12 = 300,000; × 1.5 = R$ 450,000.")],
            "regra": P("Os índices de sazonalidade dos 12 meses somam 12 (média 1): assim o ano fecha com o total anual.", "The 12 months' seasonality indices add up to 12 (average 1): that way the year adds up to the annual total."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: uma **academia** pensa em subir a mensalidade **10%** e espera perder **5% dos alunos**. Em quantos **por cento** a receita muda?",
                       "Committee case: a **gym** is considering raising the fee **10%** and expects to lose **5% of members**. By what **percentage** does revenue change?")],
        "resposta": num(PRECO_VOL, 0.05, [(5, 0.04, "10 − 5 é o atalho. Receita é preço × alunos: multiplique 1,10 × 0,95.", "10 − 5 is the shortcut. Revenue is price × members: multiply 1.10 × 0.95."),
                                          (15, 0.04, "Perder alunos diminui a receita. Multiplique 1,10 × 0,95.", "Losing members lowers revenue. Multiply 1.10 × 0.95.")], casas=1, unidade=("%", "%")),
        "pistas": [P("Receita nova ÷ receita antiga = (preço novo ÷ antigo) × (alunos novos ÷ antigos).", "New revenue ÷ old revenue = (new price ÷ old) × (new members ÷ old)."),
                   P("1,10 × 0,95 = ?", "1.10 × 0.95 = ?"),
                   P("Exemplo resolvido: 1,10 × 0,95 = 1,045. A receita sobe 4,5%, não 5%.", "Worked example: 1.10 × 0.95 = 1.045. Revenue rises 4.5%, not 5%.")],
        "regra": P("Variações de preço e de volume se multiplicam, não se somam: (1 + Δpreço) × (1 + Δvolume) − 1.", "Price and volume changes multiply, they don't add: (1 + Δprice) × (1 + Δvolume) − 1."),
    },
    "revisao": [{"quem": "tino", "pergunta": P("Os preços não mudaram, mas a receita caiu: as pessoas passaram a pedir mais sobremesa e menos lanche. Faz sentido?", "Prices didn't change, but revenue fell: people started ordering more dessert and fewer meals. Does that make sense?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Sim: o mix mudou para o produto mais barato e o preço médio caiu", "Yes: the mix shifted to the cheaper product and the average price fell", True, "Isso: o mix é um motor da receita.", "Right: the mix is a revenue driver."),
                     op("Não: sem mudar preço, a receita não muda; o sistema deve ter perdido vendas", "No: without changing prices, revenue doesn't change; the system must have lost some sales", False, "Com o mesmo número de pedidos, um mix mais barato reduz o preço médio.", "With the same number of orders, a cheaper mix lowers the average price.")]}}],
    "diario": P("Receita = volume × conversão × tíquete, cada motor numa entrada com fonte. Preço médio é ponderado pelo mix. Mês = média anual × índice de sazonalidade (índices somam 12). Preço e volume se multiplicam: (1 + Δp) × (1 + Δv) − 1.",
                "Revenue = volume × conversion × ticket, each driver in an input with a source. The average price is weighted by the mix. Month = annual average × seasonality index (indices add to 12). Price and volume multiply: (1 + Δp) × (1 + Δv) − 1."),
}

# ---------------------------------------------------------------------------------------------------
# Academia Fôlego: 1.000 alunos, churn 5% ao mês
def base_alunos(inicio, churn, novos, meses):
    b = inicio
    for _ in range(meses):
        b = b * (1 - churn) + novos
    return b


assert abs(base_alunos(1000, 0.05, 50, 6) - 1000) < 1e-9
assert 1000 <= base_alunos(1000, 0.05, 51, 6) <= 1010 and base_alunos(1000, 0.05, 52, 6) > 1010 and base_alunos(1000, 0.05, 49, 6) < 1000
PERDA_12 = (1 - 0.95 ** 12) * 100
assert 45.9 < PERDA_12 < 46.0
CHURN_ANUAL_3 = (1 - 0.97 ** 12) * 100
MRR = 200000 * (1 - 0.02 + 0.01)
assert MRR == 198000

churn = {
    "id": "clientes-que-ficam", "mundo": "06", "quem": "fox",
    "titulo": P("Clientes que ficam", "Customers who stay"),
    "seo": {"slug": "churn-e-receita-recorrente",
            "titulo": P("Churn e receita recorrente: aula grátis", "Churn and recurring revenue: free lesson"),
            "descricao": P("Aprenda a projetar uma base de clientes com churn mensal, novos clientes e receita recorrente, e a converter churn mensal em anual sem errar.",
                           "Learn to project a customer base with monthly churn, new customers and recurring revenue, and to turn monthly churn into annual churn correctly.")},
    "abertura": P("Na Sala das Vendas, a Fox desenha um balde com um furo no fundo: “Isto é uma academia. A torneira são os alunos novos. O furo é quem cancela. Se você só olha a torneira, a projeção mente”.",
                  "In the Sales Room, Fox draws a bucket with a hole in the bottom: “This is a gym. The tap is new members. The hole is those who cancel. If you only look at the tap, the projection lies”."),
    "licao": {
        "ideia": [P("Em negócios de assinatura (academia, escola, software), a receita depende da **base de clientes**. A cada mês: **base nova = base anterior − cancelamentos + novos**.",
                    "In subscription businesses (gyms, schools, software), revenue depends on the **customer base**. Each month: **new base = previous base − cancellations + new customers**."),
                  P("O **churn** é a parte da base que cancela por período. Como o churn age sobre uma base que vai diminuindo, ele **se compõe**: 5% ao mês não são 60% ao ano.",
                    "**Churn** is the share of the base that cancels per period. Because churn acts on a shrinking base, it **compounds**: 5% a month isn't 60% a year.")],
        "termos": [
            termo("Churn", "Churn", "A parte dos clientes que cancela em um período.", "The share of customers who cancel in a period.",
                  "De 100 assinantes de uma revista, 3 cancelam por mês: churn de 3%.", "Of 100 magazine subscribers, 3 cancel a month: 3% churn.",
                  "A Academia Fôlego perde 5% dos alunos todo mês.", "Academia Fôlego loses 5% of its members every month."),
            termo("Base de clientes", "Customer base", "Quantos clientes ativos existem no fim de cada período.", "How many active customers there are at the end of each period.",
                  "Quantos alunos estão matriculados hoje.", "How many students are enrolled today.",
                  "1.000 alunos no começo do ano.", "1,000 members at the start of the year."),
            termo("Receita recorrente (MRR)", "Recurring revenue (MRR)", "Receita mensal que se repete enquanto o cliente fica: base × mensalidade.", "Monthly revenue that repeats while the customer stays: base × fee.",
                  "A conta do streaming que cai todo mês.", "The streaming bill that comes every month.",
                  "1.000 alunos × R$ 120 = R$ 120 mil por mês.", "1,000 members × R$ 120 = R$ 120k a month."),
        ],
        "exemplo": {
            "contexto": P("Um app de idiomas tem **2.000 assinantes**, churn de **4% ao mês** e ganha **60 assinantes novos** por mês.", "A language app has **2,000 subscribers**, **4% monthly** churn and gains **60 new subscribers** a month."),
            "passos": [P("Cancelam 2.000 × 4% = **80**.", "2,000 × 4% = **80** cancel."),
                       P("Base no fim do mês = 2.000 − 80 + 60 = **1.980**.", "Base at month end = 2,000 − 80 + 60 = **1,980**."),
                       P("Para a base ficar estável, os novos precisam repor o churn: 2.000 × 4% = **80 por mês**.", "For the base to stay stable, new customers must replace churn: 2,000 × 4% = **80 a month**.")],
            "conclusao": P("Crescer com churn alto é encher um balde furado: a equipe de vendas corre só para ficar no lugar.", "Growing with high churn is filling a leaky bucket: the sales team runs just to stand still."),
        },
        "confira": {
            "pergunta": P("500 clientes, churn de 10% ao mês, nenhum novo. Quantos ficam depois de 1 mês?", "500 customers, 10% monthly churn, no new ones. How many remain after 1 month?"),
            "opcoes": [op("450", "450", True, "Isso: saem 50.", "Right: 50 leave."),
                       op("490", "490", False, "10% de 500 são 50, não 10.", "10% of 500 is 50, not 10."),
                       op("50", "50", False, "50 são os que saem. Ficam 450.", "50 is who leaves. 450 remain.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("A Academia Fôlego tem **1.000 alunos** e churn de **5% ao mês**. Sem nenhum aluno novo, quantos ficam depois de **1 mês**?",
                           "Academia Fôlego has **1,000 members** and **5% monthly** churn. With no new members, how many remain after **1 month**?")],
            "resposta": num(950, 0.5, [(50, 0.5, "50 são os que cancelam. Quantos ficam?", "50 is who cancels. How many remain?"),
                                       (995, 0.5, "5% de 1.000 são 50, não 5.", "5% of 1,000 is 50, not 5.")], casas=0, unidade=("alunos", "members")),
            "pistas": [P("Quantos cancelam? 1.000 × 5%.", "How many cancel? 1,000 × 5%."),
                       P("Base nova = base − cancelamentos.", "New base = base − cancellations."),
                       P("Exemplo resolvido: 1.000 × 5% = 50; 1.000 − 50 = 950.", "Worked example: 1,000 × 5% = 50; 1,000 − 50 = 950.")],
            "regra": P("Base nova = base anterior × (1 − churn) + novos.", "New base = previous base × (1 − churn) + new customers."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Calculei: 5% ao mês dá **60% de alunos perdidos** no ano. E com 40 alunos novos por mês, a base cresce, certo?",
                           "I worked it out: 5% a month means **60% of members lost** in the year. And with 40 new members a month, the base grows, right?")],
            "previsao": {"pergunta": P("Com 1.000 alunos, churn de 5% ao mês e 40 novos por mês, em 6 meses a base…", "With 1,000 members, 5% monthly churn and 40 new a month, in 6 months the base…"),
                         "opcoes": [P("Cresce", "Grows"), P("Diminui", "Shrinks"), P("Fica igual", "Stays the same")], "certa": 1,
                         "explica": P("Saem 50 por mês no começo e entram só 40: a base encolhe até uns 947 em 6 meses. Para ficar estável, precisa de 50 novos por mês (1.000 × 5%).",
                                      "50 leave a month at the start and only 40 come in: the base shrinks to about 947 in 6 months. To stay stable, it needs 50 new a month (1,000 × 5%).")},
            "bancada": {"tipo": "planilha", "titulo": P("Base de alunos da Academia Fôlego", "Academia Fôlego's member base"),
                        "instrucao": P("Mude **só os alunos novos por mês** até a base do mês 6 ficar entre 1.000 e 1.010: nem encolher, nem prometer demais.",
                                       "Change **only new members per month** until the month-6 base is between 1,000 and 1,010: no shrinking, no overpromising."),
                        "celulas": [cel("B2", "Alunos no início", "Members at the start", 1000, fmt="int"), cel("B3", "Churn mensal", "Monthly churn", 0.05, fmt="pct"),
                                    cel("B4", "Alunos novos por mês", "New members per month", 40, fmt="int"),
                                    cel("B5", "Base no mês 1", "Base in month 1", formula="=B2*(1-B3)+B4", fmt="num"),
                                    cel("B6", "Base no mês 2", "Base in month 2", formula="=B5*(1-B3)+B4", fmt="num"),
                                    cel("B7", "Base no mês 3", "Base in month 3", formula="=B6*(1-B3)+B4", fmt="num"),
                                    cel("B8", "Base no mês 4", "Base in month 4", formula="=B7*(1-B3)+B4", fmt="num"),
                                    cel("B9", "Base no mês 5", "Base in month 5", formula="=B8*(1-B3)+B4", fmt="num"),
                                    cel("B10", "Base no mês 6", "Base in month 6", formula="=B9*(1-B3)+B4", fmt="num")],
                        "editaveis": ["B4"], "saida": "B10",
                        "meta": {"tipo": "alvo", "celula": "B10", "min": 1000, "max": 1010}},
            "esperarMeta": True,
            "resposta": num(PERDA_12, 0.1, [(60, 0.1, "Esse é o atalho 5% × 12. Cada mês tira 5% de uma base menor: 1 − 0,95¹².", "That's the 5% × 12 shortcut. Each month takes 5% of a smaller base: 1 − 0.95¹².")],
                            casas=1, unidade=("% da base inicial", "% of the starting base"),
                            pergunta=("Agora a conta do Tino: sem alunos novos, que **porcentagem** dos 1.000 iniciais teria saído depois de 12 meses?",
                                      "Now Tino's sum: with no new members, what **percentage** of the original 1,000 would have left after 12 months?")),
            "pistas": [P("Para a base ficar parada, os novos repõem quem sai: base × churn.", "For the base to hold still, new members replace those who leave: base × churn."),
                       P("Sem novos, depois de 12 meses ficam 1.000 × 0,95¹² alunos.", "With no new members, after 12 months 1,000 × 0.95¹² members remain."),
                       P("Exemplo resolvido: 50 novos por mês mantêm a base em 1.000. Sem novos, 0,95¹² ≈ 0,540: saem 46,0%, não 60%.", "Worked example: 50 new a month keep the base at 1,000. With none, 0.95¹² ≈ 0.540: 46.0% leave, not 60%.")],
            "regra": P("Churn se compõe como juros: perda em n meses = 1 − (1 − churn)ⁿ. Para manter a base, novos = base × churn.", "Churn compounds like interest: loss over n months = 1 − (1 − churn)ⁿ. To hold the base, new = base × churn."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Um cliente do instituto diz que o churn dele é **3% ao mês**. Qual o **churn anual** equivalente?", "An institute client says their churn is **3% a month**. What is the equivalent **annual churn**?")],
            "resposta": num(CHURN_ANUAL_3, 0.1, [(36, 0.1, "Isso é 3% × 12. A cada mês, 3% de uma base menor: 1 − 0,97¹².", "That's 3% × 12. Each month, 3% of a smaller base: 1 − 0.97¹².")], casas=1, unidade=("% ao ano", "% a year")),
            "pistas": [P("Quanto da base fica depois de 1 mês? E de 12?", "How much of the base remains after 1 month? After 12?"),
                       P("Fica 0,97¹² da base. O churn anual é o que falta para 1.", "0.97¹² of the base remains. Annual churn is what's missing to reach 1."),
                       P("Exemplo resolvido: 0,97¹² ≈ 0,694; 1 − 0,694 = 30,6% ao ano.", "Worked example: 0.97¹² ≈ 0.694; 1 − 0.694 = 30.6% a year.")],
            "regra": P("Churn anual = 1 − (1 − churn mensal)¹². Nunca × 12.", "Annual churn = 1 − (1 − monthly churn)¹². Never × 12."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: um **software por assinatura** tem receita recorrente de **R$ 200 mil por mês**. Perde **2%** dela por cancelamentos e ganha **1%** com clientes que aumentam o plano. Qual a receita recorrente do **mês seguinte**?",
                       "Committee case: a **subscription software** has recurring revenue of **R$ 200k a month**. It loses **2%** to cancellations and gains **1%** from customers upgrading. What is **next month's** recurring revenue?")],
        "resposta": num(MRR, 0.5, [(202000, 0.5, "Os cancelamentos tiram 2% e as ampliações somam 1%: a receita cai.", "Cancellations take 2% and upgrades add 1%: revenue falls."),
                                   (196000, 0.5, "Faltou somar o 1% de clientes que aumentaram o plano.", "You left out the 1% from customers who upgraded.")], casas=0, unidade=("R$ por mês", "R$ per month")),
        "pistas": [P("Comece dos R$ 200 mil, tire o que cancelou e some a ampliação.", "Start from R$ 200k, take off what cancelled and add the upgrades."),
                   P("200.000 × (1 − 2% + 1%).", "200,000 × (1 − 2% + 1%)."),
                   P("Exemplo resolvido: 200.000 × 0,99 = R$ 198.000.", "Worked example: 200,000 × 0.99 = R$ 198,000.")],
        "regra": P("Receita recorrente nova = anterior − cancelamentos + ampliações + novos clientes. Cada parte é uma premissa própria.", "New recurring revenue = previous − cancellations + upgrades + new customers. Each part is its own assumption."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Churn de 4% ao mês. Para estimar o churn anual, o Tino fez 4% × 12 = 48%. O que você diz?", "4% monthly churn. To estimate annual churn, Tino did 4% × 12 = 48%. What do you say?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Exagera: o churn se compõe, 1 − 0,96¹² ≈ 38,7%", "It overstates: churn compounds, 1 − 0.96¹² ≈ 38.7%", True, "Isso: cada mês perde 4% de uma base menor.", "Right: each month loses 4% of a smaller base."),
                     op("Está certo: 4% vezes 12 meses dá 48%, e a conta é essa mesma", "It's right: 4% times 12 months is 48%, and that's how it works", False, "× 12 trata a base como se não diminuísse.", "× 12 treats the base as if it didn't shrink.")]}}],
    "diario": P("Base nova = base × (1 − churn) + novos. Para a base ficar estável, novos = base × churn. Churn se compõe: perda em n meses = 1 − (1 − churn)ⁿ, nunca × n. Receita recorrente = base × mensalidade, com cancelamentos, ampliações e novos separados.",
                "New base = base × (1 − churn) + new. For a stable base, new = base × churn. Churn compounds: loss over n months = 1 − (1 − churn)ⁿ, never × n. Recurring revenue = base × fee, with cancellations, upgrades and new customers kept apart."),
}

# ===================================================================================================
# MUNDO 07 · COSTS
# ===================================================================================================
FV = cats(("f", "Fixo (não muda com o volume no mês)", "Fixed (doesn't change with volume in the month)"),
          ("v", "Variável (acompanha o volume)", "Variable (follows volume)"))
# Quiosque Brasa (Praça Aurora): preço 30, insumos 12, cartão 3%, 8.000 pedidos, fixos 120.000
MC_BRASA = 30 - 12 - 30 * 0.03
LUCRO_BRASA = MC_BRASA * 8000 - 120000
assert abs(MC_BRASA - 17.1) < 1e-9 and abs(LUCRO_BRASA - 16800) < 1e-6
MC_27 = 27 - 12 - 27 * 0.03
VOL_27 = (LUCRO_BRASA + 120000) / MC_27
assert 9640 < VOL_27 < 9641
assert 16800 <= MC_27 * 9641 - 120000 <= 17000 and MC_27 * 9655 - 120000 > 17000
MCP_BRASA = MC_BRASA / 30 * 100
assert abs(MCP_BRASA - 57) < 1e-9

custos = {
    "id": "fixo-variavel-e-margem", "mundo": "07", "quem": "fox",
    "titulo": P("Fixo, variável e margem", "Fixed, variable and margin"),
    "seo": {"slug": "custo-fixo-variavel-margem-de-contribuicao",
            "titulo": P("Custo fixo, variável e margem", "Fixed and variable costs and margin"),
            "descricao": P("Aprenda a separar custos fixos e variáveis, calcular a margem de contribuição e ver quanto volume um desconto exige, numa planilha de quiosque fictício.",
                           "Learn to split fixed and variable costs, work out the contribution margin and see how much volume a discount demands, in a fictional kiosk's sheet.")},
    "abertura": P("A Oficina de Custos tem uma balança antiga em cima da mesa. A Fox põe um pedido de lanche num prato e o aluguel da loja no outro: “Um destes sobe e desce com as vendas. O outro chega todo mês, vendendo ou não. Confundir os dois é o erro mais caro de uma planilha”.",
                  "The Costs Workshop has an old scale on the desk. Fox puts a meal order on one pan and the shop's rent on the other: “One of these goes up and down with sales. The other arrives every month, sell or not. Mixing them up is a spreadsheet's most expensive mistake”."),
    "licao": {
        "ideia": [P("**Custos variáveis** acompanham o volume: ingredientes, embalagem, taxa do cartão. **Custos fixos** chegam todo mês, num certo intervalo de volume: aluguel, salários da equipe, seguro.",
                    "**Variable costs** follow volume: ingredients, packaging, card fees. **Fixed costs** arrive every month, within a range of volume: rent, staff salaries, insurance."),
                  P("A **margem de contribuição** é o que cada venda deixa depois dos custos variáveis: **preço − custo variável**. É com ela que se pagam os fixos; o que sobra é lucro.",
                    "The **contribution margin** is what each sale leaves after variable costs: **price − variable cost**. It pays the fixed costs; what's left is profit.")],
        "termos": [
            termo("Custo variável", "Variable cost", "Custo que cresce junto com cada unidade vendida.", "A cost that grows with each unit sold.",
                  "A gasolina de uma viagem: quanto mais longe, mais gasta.", "The fuel for a trip: the further, the more you spend.",
                  "R$ 12 de insumos e 3% de taxa de cartão por lanche.", "R$ 12 of ingredients and a 3% card fee per meal."),
            termo("Custo fixo", "Fixed cost", "Custo que não muda com o volume do mês, dentro de uma capacidade.", "A cost that doesn't change with the month's volume, within a capacity.",
                  "O aluguel da casa, com muita ou pouca gente morando nela.", "The house rent, however many people live there.",
                  "R$ 120 mil por mês de aluguel, equipe e seguros.", "R$ 120k a month of rent, staff and insurance."),
            termo("Margem de contribuição", "Contribution margin", "Preço menos custos variáveis, por unidade ou no total. Paga os fixos.", "Price minus variable costs, per unit or in total. It pays the fixed costs.",
                  "O que sobra de cada brigadeiro vendido depois do chocolate e da forminha.", "What's left from each brigadeiro sold after the chocolate and the paper cup.",
                  "R$ 30 − R$ 12 − R$ 0,90 = R$ 17,10 por lanche.", "R$ 30 − R$ 12 − R$ 0.90 = R$ 17.10 per meal."),
        ],
        "exemplo": {
            "contexto": P("Uma pizzaria vende pizza a **R$ 50**, com **R$ 20** de ingredientes e caixa. Os fixos são **R$ 30.000 por mês** e ela vende **1.200 pizzas**.",
                          "A pizzeria sells pizza at **R$ 50**, with **R$ 20** of ingredients and box. Fixed costs are **R$ 30,000 a month** and it sells **1,200 pizzas**."),
            "passos": [P("Margem de contribuição = 50 − 20 = **R$ 30 por pizza**.", "Contribution margin = 50 − 20 = **R$ 30 per pizza**."),
                       P("Margem total = 30 × 1.200 = **R$ 36.000**.", "Total margin = 30 × 1,200 = **R$ 36,000**."),
                       P("Lucro = 36.000 − 30.000 = **R$ 6.000**. A margem em % é 30 ÷ 50 = **60%**.", "Profit = 36,000 − 30,000 = **R$ 6,000**. The margin in % is 30 ÷ 50 = **60%**.")],
            "conclusao": P("Com a margem por unidade, dá para responder rápido: “e se vender 100 a mais?” São R$ 3.000 a mais de lucro, porque os fixos já estão pagos.", "With the per-unit margin you can answer fast: “what if we sell 100 more?” That's R$ 3,000 more profit, because the fixed costs are already paid."),
        },
        "confira": {
            "pergunta": P("Um produto custa R$ 8 de material e é vendido por R$ 20. A margem de contribuição por unidade é…", "A product costs R$ 8 in materials and sells for R$ 20. The contribution margin per unit is…"),
            "opcoes": [op("R$ 12", "R$ 12", True, "Isso: 20 − 8.", "Right: 20 − 8."),
                       op("R$ 28", "R$ 28", False, "A margem é o que sobra, não a soma.", "The margin is what's left, not the sum."),
                       op("40%", "40%", False, "40% é 8 ÷ 20, a parte do custo. A margem é 60% (12 ÷ 20).", "40% is 8 ÷ 20, the cost share. The margin is 60% (12 ÷ 20).")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Os custos do Quiosque Brasa, na Praça Aurora, vieram numa lista só. Separe os fixos dos variáveis.", "Quiosque Brasa's costs, at Praça Aurora, came in a single list. Separate fixed from variable.")],
            "bancada": {"tipo": "classificar", "titulo": P("Custos do Quiosque Brasa", "Quiosque Brasa's costs"), "categorias": FV, "itens": [
                {"texto": P("**Aluguel** do ponto na praça", "Food court spot **rent**"), "certa": "f", "fb": P("O aluguel vem igual, vendendo 5 ou 500 lanches.", "Rent is the same whether you sell 5 or 500 meals.")},
                {"texto": P("**Pão, carne e queijo** de cada lanche", "**Bread, meat and cheese** for each meal"), "certa": "v", "fb": P("Cada lanche vendido gasta mais insumo.", "Every meal sold uses more ingredients.")},
                {"texto": P("**Taxa do cartão**, 3% de cada venda", "**Card fee**, 3% of each sale"), "certa": "v", "fb": P("É uma porcentagem da venda: cresce com ela.", "It's a percentage of the sale: it grows with it.")},
                {"texto": P("**Salário do gerente**", "**Manager's salary**"), "certa": "f", "fb": P("O gerente recebe o mesmo, num mês fraco ou forte.", "The manager is paid the same in a weak or strong month.")},
                {"texto": P("**Embalagem** de cada pedido", "**Packaging** for each order"), "certa": "v", "fb": P("Uma embalagem por pedido: variável.", "One package per order: variable.")},
                {"texto": P("**Seguro** anual do quiosque, pago em 12 parcelas", "Kiosk's annual **insurance**, paid in 12 instalments"), "certa": "f", "fb": P("Não depende de quantos lanches saem.", "It doesn't depend on how many meals go out.")},
            ]},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Imagine um mês com o dobro de pedidos. Que custos dobram?", "Imagine a month with twice the orders. Which costs double?"),
                       P("Porcentagem sobre a venda é variável, mesmo sendo cobrada pelo banco.", "A percentage of the sale is variable, even if the bank charges it."),
                       P("Exemplo resolvido: insumos, taxa do cartão e embalagem = variáveis; aluguel, gerente e seguro = fixos.", "Worked example: ingredients, card fee and packaging = variable; rent, manager and insurance = fixed.")],
            "regra": P("Fixo ou variável se decide perguntando: se o volume dobrar, este custo dobra?", "Fixed or variable is decided by asking: if volume doubles, does this cost double?"),
        },
        {
            "quem": "tino",
            "pergunta": [P("Ideia: baixar o lanche de R$ 30 para **R$ 27**, 10% de desconto. Se vender uns 10% a mais, o lucro fica igual, né?",
                           "Idea: cut the meal from R$ 30 to **R$ 27**, a 10% discount. If we sell about 10% more, profit stays the same, right?")],
            "previsao": {"pergunta": P("Para manter o lucro de R$ 16.800 com o preço 10% menor, o volume precisa subir…", "To keep the R$ 16,800 profit with a 10% lower price, volume must rise…"),
                         "opcoes": [P("Uns 10%", "About 10%"), P("Uns 20%", "About 20%"), P("Uns 5%", "About 5%")], "certa": 1,
                         "explica": P("O desconto sai inteiro da margem: ela cai de R$ 17,10 para R$ 14,19 por lanche (−17%). Para pagar os mesmos fixos e o mesmo lucro, o volume sobe uns 20%.",
                                      "The discount comes entirely out of the margin: it falls from R$ 17.10 to R$ 14.19 per meal (−17%). To pay the same fixed costs and profit, volume rises about 20%.")},
            "bancada": {"tipo": "planilha", "titulo": P("Quiosque Brasa com o lanche a R$ 27", "Quiosque Brasa with the meal at R$ 27"),
                        "instrucao": P("Hoje são 8.000 lanches e lucro de R$ 16.800. Mude **só os lanches por mês** até o lucro voltar a ficar entre R$ 16.800 e R$ 17.000.",
                                       "Today it's 8,000 meals and a R$ 16,800 profit. Change **only meals per month** until profit is back between R$ 16,800 and R$ 17,000."),
                        "celulas": [cel("B2", "Preço do lanche", "Meal price", 27), cel("B3", "Insumos por lanche", "Ingredients per meal", 12),
                                    cel("B4", "Taxa do cartão", "Card fee", 0.03, fmt="pct"), cel("B5", "Lanches por mês", "Meals per month", 8000, fmt="int"),
                                    cel("B6", "Custos fixos do mês", "Monthly fixed costs", 120000),
                                    cel("B7", "Margem de contribuição por lanche", "Contribution margin per meal", formula="=B2-B3-B2*B4"),
                                    cel("B8", "Margem de contribuição total", "Total contribution margin", formula="=B7*B5"),
                                    cel("B9", "Lucro do mês", "Monthly profit", formula="=B8-B6")],
                        "editaveis": ["B5"], "saida": "B9",
                        "meta": {"tipo": "alvo", "celula": "B9", "min": 16800, "max": 17000}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("São uns 9.641 lanches, 20,5% a mais. O que você diz ao Tino?", "That's about 9,641 meals, 20.5% more. What do you tell Tino?"), "opcoes": [
                op("O desconto só compensa se o volume subir uns 20%: é preciso justificar essa premissa antes de baixar o preço", "The discount only pays if volume rises about 20%: that assumption needs justifying before cutting the price", True,
                   "Isso. Um desconto pequeno no preço vira um corte grande na margem, e a premissa de volume tem que aguentar isso.", "Right. A small price discount becomes a big margin cut, and the volume assumption has to carry that."),
                op("Pode baixar: 10% de desconto pede só 10% a mais de volume, e isso qualquer promoção consegue", "Go ahead: a 10% discount only needs 10% more volume, and any promotion can manage that", False, "Com 8.800 lanches o lucro cai para uns R$ 4.900.", "With 8,800 meals profit drops to about R$ 4,900."),
                op("Desconto sempre aumenta o lucro, porque vende mais", "Discounts always raise profit, because you sell more", False, "Só se o volume extra cobrir a margem perdida em todos os lanches.", "Only if the extra volume covers the margin lost on every meal.")]},
            "pistas": [P("Com R$ 27, quanto sobra de cada lanche? 27 − 12 − 3% de 27.", "At R$ 27, how much is left from each meal? 27 − 12 − 3% of 27."),
                       P("Lanches necessários = (fixos + lucro desejado) ÷ margem por lanche.", "Meals needed = (fixed costs + target profit) ÷ margin per meal."),
                       P("Exemplo resolvido: margem = 14,19; (120.000 + 16.800) ÷ 14,19 ≈ 9.641 lanches. Digite 9641.", "Worked example: margin = 14.19; (120,000 + 16,800) ÷ 14.19 ≈ 9,641 meals. Type 9641.")],
            "regra": P("Desconto sai inteiro da margem de contribuição. Volume necessário = (fixos + lucro) ÷ margem por unidade.", "A discount comes entirely out of the contribution margin. Volume needed = (fixed + profit) ÷ margin per unit."),
        },
        {
            "quem": "vera",
            "pergunta": [P("De volta ao preço de R$ 30: margem de R$ 17,10 por lanche. Qual a **margem de contribuição em %** do preço?",
                           "Back to the R$ 30 price: a R$ 17.10 margin per meal. What is the **contribution margin as a %** of price?")],
            "resposta": num(MCP_BRASA, 0.05, [(60, 0.05, "60% esquece a taxa do cartão. Ela também é variável.", "60% forgets the card fee. It's variable too."),
                                              (43, 0.05, "43% é a parte dos custos variáveis. A margem é o resto.", "43% is the variable-cost share. The margin is the rest.")], casas=1, unidade=("%", "%")),
            "pistas": [P("Margem em % = margem por unidade ÷ preço.", "Margin in % = margin per unit ÷ price."),
                       P("17,10 ÷ 30 = ?", "17.10 ÷ 30 = ?"),
                       P("Exemplo resolvido: 17,10 ÷ 30 = 0,57 = 57%.", "Worked example: 17.10 ÷ 30 = 0.57 = 57%.")],
            "regra": P("Margem de contribuição % = (preço − variáveis) ÷ preço. Mostra quanto de cada real vendido sobra para os fixos.", "Contribution margin % = (price − variable) ÷ price. It shows how much of each real sold is left for fixed costs."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: uma **lavanderia de autoatendimento**. Classifique cada custo.", "Committee case: a **self-service laundromat**. Classify each cost.")],
        "bancada": {"tipo": "classificar", "titulo": P("Custos da lavanderia", "Laundromat costs"), "categorias": FV, "itens": [
            {"texto": P("**Energia e água** de cada ciclo de lavagem", "**Power and water** for each wash cycle"), "certa": "v", "fb": P("Cada ciclo gasta mais: variável.", "Each cycle uses more: variable.")},
            {"texto": P("**Aluguel** da loja", "Shop **rent**"), "certa": "f", "fb": P("Igual todo mês: fixo.", "The same every month: fixed.")},
            {"texto": P("**Sabão** por lavagem", "**Detergent** per wash"), "certa": "v", "fb": P("Acompanha as lavagens: variável.", "Follows the washes: variable.")},
            {"texto": P("**Contador**, mensalidade fixa", "**Accountant**, flat monthly fee"), "certa": "f", "fb": P("Não muda com o número de lavagens.", "It doesn't change with the number of washes.")},
            {"texto": P("**Comissão do aplicativo**, 15% de cada pagamento", "**App commission**, 15% of each payment"), "certa": "v", "fb": P("Porcentagem da venda: variável.", "A percentage of the sale: variable.")},
        ]},
        "resposta": {"tipo": "meta"},
        "pistas": [P("Se o número de lavagens dobrar, o que dobra junto?", "If the number of washes doubles, what doubles with it?"),
                   P("Comissão em % da venda é variável.", "A commission as a % of sales is variable."),
                   P("Exemplo resolvido: energia, sabão e comissão = variáveis; aluguel e contador = fixos.", "Worked example: power, detergent and commission = variable; rent and accountant = fixed.")],
        "regra": P("A mesma pergunta serve para qualquer negócio: o custo acompanha o volume?", "The same question works for any business: does the cost follow volume?"),
    },
    "revisao": [{"quem": "tino", "pergunta": P("Margem de contribuição de R$ 10 por unidade e fixos já pagos. Vender 50 unidades a mais aumenta o lucro em…", "Contribution margin of R$ 10 per unit and fixed costs already covered. Selling 50 more units raises profit by…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("R$ 500", "R$ 500", True, "Isso: 50 × 10. Os fixos não mudam.", "Right: 50 × 10. Fixed costs don't change."),
                     op("Depende do preço de venda inteiro", "It depends on the whole selling price", False, "O preço inteiro não vira lucro: os variáveis saem de cada unidade.", "The whole price doesn't become profit: variable costs come out of each unit.")]}}],
    "diario": P("Fixo ou variável: se o volume dobrar, o custo dobra? Margem de contribuição = preço − variáveis; ela paga os fixos e o resto é lucro. Desconto sai inteiro da margem. Volume necessário = (fixos + lucro desejado) ÷ margem por unidade.",
                "Fixed or variable: if volume doubles, does the cost double? Contribution margin = price − variable costs; it pays the fixed costs and the rest is profit. A discount comes entirely out of the margin. Volume needed = (fixed + target profit) ÷ margin per unit."),
}

# ---------------------------------------------------------------------------------------------------
# Quiosque Doce Praça: preço 20, variável 8, fixos 36.000/mês
PE_DOCE = 36000 / (20 - 8)
assert PE_DOCE == 3000
assert 12 * 4000 - 36000 == 12000 and 12 * 4400 - 36000 == 16800
assert 12000 <= 12 * 4025 - 36000 <= 12300 and 12 * 4026 - 36000 > 12300 and 12 * 3999 - 36000 < 12000
LUCRO_DEGRAU = 12 * 5000 - (36000 + 6000)
assert LUCRO_DEGRAU == 18000
MS_DOCE = (3900 - 3000) / 3900 * 100

equilibrio = {
    "id": "o-ponto-de-equilibrio", "mundo": "07", "quem": "vera",
    "titulo": P("O ponto de equilíbrio", "The break-even point"),
    "seo": {"slug": "ponto-de-equilibrio-como-calcular",
            "titulo": P("Ponto de equilíbrio: como calcular", "Break-even point: how to calculate it"),
            "descricao": P("Aprenda a calcular o ponto de equilíbrio, o volume para um lucro-alvo, a alavancagem operacional e a margem de segurança, com custos fixos em degraus.",
                           "Learn to calculate the break-even point, the volume for a target profit, operating leverage and the margin of safety, with stepped fixed costs.")},
    "abertura": P("A Vera chega na Oficina de Custos com um pedido do Quiosque Doce Praça: “Quantos doces precisamos vender para não perder dinheiro?”. Ela sorri: “Essa é a pergunta mais feita no instituto. E a resposta muda quando a fila cresce demais”.",
                  "Vera arrives at the Costs Workshop with a request from Quiosque Doce Praça: “How many sweets do we need to sell not to lose money?”. She smiles: “That's the most asked question at the institute. And the answer changes when the queue grows too long”."),
    "licao": {
        "ideia": [P("O **ponto de equilíbrio** é o volume em que a margem de contribuição paga exatamente os custos fixos: **lucro zero**. Equilíbrio = **fixos ÷ margem por unidade**.",
                    "The **break-even point** is the volume at which the contribution margin exactly pays the fixed costs: **zero profit**. Break-even = **fixed costs ÷ margin per unit**."),
                  P("Acima dele, cada unidade soma a margem inteira ao lucro: por isso o lucro cresce, em %, mais que as vendas (**alavancagem operacional**). E custo fixo não é eterno: com mais volume, ele sobe **em degraus**.",
                    "Above it, each unit adds its whole margin to profit: that's why profit grows, in %, faster than sales (**operating leverage**). And fixed costs aren't forever: with more volume, they rise **in steps**.")],
        "termos": [
            termo("Ponto de equilíbrio", "Break-even point", "Volume em que receita = custos totais; o lucro é zero.", "The volume at which revenue = total costs; profit is zero.",
                  "Quantos copos de limonada pagam o carrinho alugado.", "How many cups of lemonade pay for the rented cart.",
                  "3.000 doces por mês pagam os R$ 36 mil de fixos.", "3,000 sweets a month pay the R$ 36k of fixed costs."),
            termo("Alavancagem operacional", "Operating leverage", "Quanto o lucro varia, em %, para cada % de variação nas vendas. Alta quando os fixos pesam muito.", "How much profit changes, in %, for each % change in sales. High when fixed costs weigh a lot.",
                  "Um cinema cheio ou vazio custa quase o mesmo: cada ingresso a mais é quase todo lucro.", "A full or empty cinema costs almost the same: each extra ticket is nearly all profit.",
                  "Vendas +10% e lucro +40% no Doce Praça.", "Sales +10% and profit +40% at Doce Praça."),
            termo("Custo fixo em degraus", "Stepped fixed cost", "Custo fixo que sobe de uma vez quando a capacidade acaba.", "A fixed cost that jumps once capacity runs out.",
                  "Um ônibus lotado: o próximo passageiro exige outro ônibus.", "A full bus: the next passenger needs another bus."),
            termo("Margem de segurança", "Margin of safety", "Quanto as vendas podem cair antes de chegar ao equilíbrio, em % das vendas atuais.", "How far sales can fall before reaching break-even, as a % of current sales.",
                  "A folga no tanque antes de acender a luz da reserva.", "The slack in the tank before the fuel light comes on.",
                  "Vende 3.900, equilíbrio em 3.000: folga de 23%.", "Sells 3,900, break-even at 3,000: 23% slack."),
        ],
        "exemplo": {
            "contexto": P("Uma barraca vende sucos a **R$ 10**, com **R$ 4** de fruta e copo. Os fixos são **R$ 9.000 por mês**.", "A stall sells juices at **R$ 10**, with **R$ 4** of fruit and cup. Fixed costs are **R$ 9,000 a month**."),
            "passos": [P("Margem por suco = 10 − 4 = **R$ 6**.", "Margin per juice = 10 − 4 = **R$ 6**."),
                       P("Equilíbrio = 9.000 ÷ 6 = **1.500 sucos por mês**.", "Break-even = 9,000 ÷ 6 = **1,500 juices a month**."),
                       P("Para lucrar R$ 3.000: (9.000 + 3.000) ÷ 6 = **2.000 sucos**.", "To make R$ 3,000: (9,000 + 3,000) ÷ 6 = **2,000 juices**.")],
            "conclusao": P("Dividir os fixos pelo preço inteiro (9.000 ÷ 10 = 900) é o erro clássico: esquece que cada suco também gasta fruta.", "Dividing fixed costs by the full price (9,000 ÷ 10 = 900) is the classic mistake: it forgets each juice also uses fruit."),
        },
        "confira": {
            "pergunta": P("Fixos de R$ 20.000, preço R$ 25, variável R$ 15. O ponto de equilíbrio é…", "Fixed costs of R$ 20,000, price R$ 25, variable R$ 15. Break-even is…"),
            "opcoes": [op("2.000 unidades", "2,000 units", True, "Isso: 20.000 ÷ (25 − 15).", "Right: 20,000 ÷ (25 − 15)."),
                       op("800 unidades", "800 units", False, "Você dividiu pelo preço inteiro. Use a margem.", "You divided by the full price. Use the margin."),
                       op("1.333 unidades", "1,333 units", False, "Você dividiu pelo custo variável. Use a margem.", "You divided by the variable cost. Use the margin.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("O Doce Praça vende cada doce a **R$ 20**, com **R$ 8** de custo variável. Os fixos são **R$ 36.000 por mês**. Qual o **ponto de equilíbrio** em doces por mês?",
                           "Doce Praça sells each sweet at **R$ 20**, with **R$ 8** of variable cost. Fixed costs are **R$ 36,000 a month**. What is the **break-even point** in sweets per month?")],
            "resposta": num(PE_DOCE, 0.5, [(1800, 0.5, "Você dividiu pelo preço inteiro. Cada doce também gasta R$ 8.", "You divided by the full price. Each sweet also costs R$ 8."),
                                           (4500, 0.5, "Você dividiu pelo custo variável. Use a margem: 20 − 8.", "You divided by the variable cost. Use the margin: 20 − 8.")], casas=0, unidade=("doces por mês", "sweets per month")),
            "pistas": [P("Quanto cada doce deixa para pagar os fixos?", "How much does each sweet leave to pay fixed costs?"),
                       P("Equilíbrio = fixos ÷ margem por unidade.", "Break-even = fixed costs ÷ margin per unit."),
                       P("Exemplo resolvido: margem = 20 − 8 = 12; 36.000 ÷ 12 = 3.000 doces.", "Worked example: margin = 20 − 8 = 12; 36,000 ÷ 12 = 3,000 sweets.")],
            "regra": P("Ponto de equilíbrio = custos fixos ÷ margem de contribuição por unidade.", "Break-even point = fixed costs ÷ contribution margin per unit."),
        },
        {
            "quem": "tino",
            "pergunta": [P("O dono quer **lucro de R$ 12 mil por mês**. Fácil: é só vender uns 600 doces a mais, porque 12.000 ÷ 20 = 600!",
                           "The owner wants a **R$ 12k monthly profit**. Easy: just sell about 600 more sweets, because 12,000 ÷ 20 = 600!")],
            "previsao": {"pergunta": P("Para lucrar R$ 12 mil, quantos doces a mais que o equilíbrio (3.000)?", "To make R$ 12k, how many sweets above break-even (3,000)?"),
                         "opcoes": [P("Uns 600", "About 600"), P("Uns 1.000", "About 1,000"), P("Uns 1.500", "About 1,500")], "certa": 1,
                         "explica": P("Acima do equilíbrio, cada doce soma a margem de R$ 12, não o preço de R$ 20: 12.000 ÷ 12 = 1.000 doces a mais, 4.000 no total.",
                                      "Above break-even, each sweet adds the R$ 12 margin, not the R$ 20 price: 12,000 ÷ 12 = 1,000 more sweets, 4,000 in total.")},
            "bancada": {"tipo": "planilha", "titulo": P("Lucro do Doce Praça", "Doce Praça's profit"),
                        "instrucao": P("Mude **só os doces por mês** até o lucro ficar entre R$ 12.000 e R$ 12.300.", "Change **only sweets per month** until profit is between R$ 12,000 and R$ 12,300."),
                        "celulas": [cel("B2", "Preço do doce", "Sweet price", 20), cel("B3", "Custo variável por doce", "Variable cost per sweet", 8),
                                    cel("B4", "Custos fixos do mês", "Monthly fixed costs", 36000), cel("B5", "Doces por mês", "Sweets per month", 3000, fmt="int"),
                                    cel("B6", "Margem de contribuição total", "Total contribution margin", formula="=(B2-B3)*B5"),
                                    cel("B7", "Lucro do mês", "Monthly profit", formula="=B6-B4")],
                        "editaveis": ["B5"], "saida": "B7",
                        "meta": {"tipo": "alvo", "celula": "B7", "min": 12000, "max": 12300}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Agora, de 4.000 para 4.400 doces (vendas +10%), o lucro vai de R$ 12.000 para R$ 16.800. Quanto subiu o lucro e por quê?",
                                                          "Now, from 4,000 to 4,400 sweets (sales +10%), profit goes from R$ 12,000 to R$ 16,800. How much did profit rise and why?"), "opcoes": [
                op("40%: os fixos já estavam pagos, então os 400 doces extras são margem pura", "40%: fixed costs were already paid, so the 400 extra sweets are pure margin", True,
                   "Isso é alavancagem operacional. Ela também funciona ao contrário: vendas −10% derrubam o lucro 40%.", "That's operating leverage. It also works in reverse: sales −10% knock profit down 40%."),
                op("10%, igual às vendas", "10%, same as sales", False, "O lucro subiu R$ 4.800 sobre R$ 12.000: 40%.", "Profit rose R$ 4,800 on R$ 12,000: 40%."),
                op("40%, porque o preço de cada doce aumentou junto com o volume vendido no período", "40%, because the price of each sweet went up along with the volume sold", False, "O preço continuou R$ 20. Só o volume mudou.", "The price stayed at R$ 20. Only volume changed.")]},
            "pistas": [P("Doces necessários = (fixos + lucro desejado) ÷ margem por doce.", "Sweets needed = (fixed costs + target profit) ÷ margin per sweet."),
                       P("(36.000 + 12.000) ÷ 12 = ?", "(36,000 + 12,000) ÷ 12 = ?"),
                       P("Exemplo resolvido: 48.000 ÷ 12 = 4.000 doces. Digite 4000.", "Worked example: 48,000 ÷ 12 = 4,000 sweets. Type 4000.")],
            "regra": P("Volume para um lucro-alvo = (fixos + lucro) ÷ margem por unidade. Acima do equilíbrio, o lucro cresce mais rápido que as vendas.", "Volume for a target profit = (fixed + profit) ÷ margin per unit. Above break-even, profit grows faster than sales."),
        },
        {
            "quem": "fox",
            "pergunta": [P("Acima de **4.500 doces por mês** o quiosque precisa de um segundo atendente: os fixos sobem **R$ 6.000**, para R$ 42.000. Qual o **lucro** vendendo **5.000 doces**?",
                           "Above **4,500 sweets a month** the kiosk needs a second attendant: fixed costs rise **R$ 6,000**, to R$ 42,000. What is **profit** selling **5,000 sweets**?")],
            "resposta": num(LUCRO_DEGRAU, 0.5, [(24000, 0.5, "Esse lucro usa os fixos antigos. Com 5.000 doces, o segundo atendente já entrou.", "That profit uses the old fixed costs. At 5,000 sweets, the second attendant is already in."),
                                                (60000, 0.5, "Essa é a margem total. Falta tirar os fixos.", "That's the total margin. Fixed costs still need taking off.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Margem total = 12 × 5.000.", "Total margin = 12 × 5,000."),
                       P("Os fixos agora são 36.000 + 6.000.", "Fixed costs are now 36,000 + 6,000."),
                       P("Exemplo resolvido: 60.000 − 42.000 = R$ 18.000.", "Worked example: 60,000 − 42,000 = R$ 18,000.")],
            "regra": P("Custo fixo é fixo dentro de uma capacidade. O modelo precisa mostrar o degrau quando o volume passa dela.", "A fixed cost is fixed within a capacity. The model has to show the step when volume goes past it."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("O comitê quer a folga do Doce Praça: ele vende hoje **3.900 doces** e o equilíbrio é **3.000**. Qual a **margem de segurança** em % das vendas atuais?",
                       "The committee wants Doce Praça's slack: it sells **3,900 sweets** today and break-even is **3,000**. What is the **margin of safety** as a % of current sales?")],
        "resposta": num(MS_DOCE, 0.1, [(30, 0.1, "Você dividiu pela venda de equilíbrio. A folga é sobre as vendas atuais.", "You divided by break-even sales. The slack is measured against current sales."),
                                       (900, 1, "900 doces é a folga em unidades. O comitê quer em %.", "900 sweets is the slack in units. The committee wants it in %.")], casas=1, unidade=("%", "%")),
        "pistas": [P("Quanto as vendas podem cair antes do lucro zerar?", "How far can sales fall before profit hits zero?"),
                   P("(vendas atuais − equilíbrio) ÷ vendas atuais.", "(current sales − break-even) ÷ current sales."),
                   P("Exemplo resolvido: (3.900 − 3.000) ÷ 3.900 ≈ 23,1%.", "Worked example: (3,900 − 3,000) ÷ 3,900 ≈ 23.1%.")],
        "regra": P("Margem de segurança = (vendas − equilíbrio) ÷ vendas. Quanto menor, mais um tropeço vira prejuízo.", "Margin of safety = (sales − break-even) ÷ sales. The smaller it is, the more a stumble becomes a loss."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Fixos de R$ 18.000, preço R$ 15, variável R$ 6. Qual o ponto de equilíbrio?", "Fixed costs of R$ 18,000, price R$ 15, variable R$ 6. What is break-even?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("2.000 unidades", "2,000 units", True, "Isso: 18.000 ÷ (15 − 6).", "Right: 18,000 ÷ (15 − 6)."),
                     op("1.200 unidades", "1,200 units", False, "Isso divide pelo preço inteiro; use a margem de R$ 9.", "That divides by the full price; use the R$ 9 margin.")]}}],
    "diario": P("Equilíbrio = fixos ÷ margem por unidade; lucro-alvo = (fixos + lucro) ÷ margem. Acima do equilíbrio cada unidade é margem pura: o lucro varia mais que as vendas (alavancagem operacional), para cima e para baixo. Fixo é fixo até a capacidade; depois sobe em degrau. Margem de segurança = (vendas − equilíbrio) ÷ vendas.",
                "Break-even = fixed ÷ margin per unit; target profit = (fixed + profit) ÷ margin. Above break-even each unit is pure margin: profit swings more than sales (operating leverage), up and down. Fixed is fixed up to capacity; then it steps up. Margin of safety = (sales − break-even) ÷ sales."),
}

MUNDOS = [
    {"numero": "05", "nome": "Accounting", "tema": P("DRE, balanço, DFC e competência versus caixa", "Income statement, balance sheet, cash flow and accrual versus cash"),
     "resumo": P("Classificar transações, fechar o balanço e explicar por que lucro não é caixa.", "Classify transactions, balance the balance sheet and explain why profit is not cash."),
     "missoes": ["lucro-nao-e-caixa", "o-balanco-fecha"]},
    {"numero": "06", "nome": "Revenue", "tema": P("Volume, preço, mix, sazonalidade e churn", "Volume, price, mix, seasonality and churn"),
     "resumo": P("Projetar receitas a partir de motores: visitantes, conversão, tíquete, mix e clientes que ficam.", "Project revenue from drivers: visitors, conversion, ticket, mix and customers who stay."),
     "missoes": ["volume-vezes-preco", "clientes-que-ficam"]},
    {"numero": "07", "nome": "Costs", "tema": P("Custos fixos e variáveis, margem e ponto de equilíbrio", "Fixed and variable costs, margin and break-even"),
     "resumo": P("Separar custos, calcular a margem de contribuição e achar o volume que paga a operação.", "Split costs, work out the contribution margin and find the volume that pays for the operation."),
     "missoes": ["fixo-variavel-e-margem", "o-ponto-de-equilibrio"]},
]
MISSOES = [competencia, balanco, volume_preco, churn, custos, equilibrio]
