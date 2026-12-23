"""Fox.fin · missões dos mundos 11 (Three Statements), 12 (Planning) e 13 (Project Finance).

Mesmo formato das missões de gerar_missoes.py. Empresas e números são fictícios, para ensinar.
"""
from base_missoes import P, op, termo, cel, num, cats, vpl, tir

# ===================================================================================================
# MUNDO 11 · THREE STATEMENTS
# ===================================================================================================
# Lavanderia Bolha (um ano): abertura caixa 50, clientes 40, imobilizado 100 | dívida 60, capital 100, lucros acumulados 30 (R$ mil)
CX_FIM = 50000 + 30000 + 10000 - 8000 - 25000 + 20000 - 12000
ATIVO_FIM = CX_FIM + (40000 + 8000) + (100000 + 25000 - 10000)
PPL_FIM = (60000 + 20000) + 100000 + (30000 + 30000 - 12000)
assert CX_FIM == 65000 and ATIVO_FIM == PPL_FIM == 228000
assert 50000 + 40000 + 100000 == 60000 + 100000 + 30000
assert ATIVO_FIM - ((60000 + 20000) + 100000 + (3000 + 30000 - 12000)) == 27000
LA_FIM = 200000 + 80000 - 30000

LIGA = cats(("l", "Patrimônio líquido", "Equity"), ("a", "Ativo", "Assets"), ("p", "Passivo", "Liabilities"))

ligadas = {
    "id": "as-tres-demonstracoes-ligadas", "mundo": "11", "quem": "fox",
    "titulo": P("As três demonstrações ligadas", "The three statements linked"),
    "seo": {"slug": "como-ligar-dre-balanco-e-fluxo-de-caixa",
            "titulo": P("Como ligar DRE, balanço e caixa", "How to link the three statements"),
            "descricao": P("Aprenda a integrar DRE, balanço e fluxo de caixa num modelo: lucro vai ao patrimônio, caixa da DFC vai ao balanço e a checagem fecha.",
                           "Learn to link the income statement, balance sheet and cash flow in a model: profit goes to equity, cash to the balance sheet, and the check closes.")},
    "abertura": P("No 3º andar do Instituto Meridian fica a Sala de Integração: três quadros na parede, ligados por fios vermelhos. A Fox puxa um deles e os outros dois balançam: “Num modelo de verdade, nenhum número vive sozinho. Mexeu no lucro, o balanço e o caixa sentem”.",
                  "On the Meridian Institute's 3rd floor is the Integration Room: three boards on the wall, tied by red threads. Fox tugs one and the other two sway: “In a real model, no number lives alone. Touch profit, and the balance sheet and cash feel it”."),
    "licao": {
        "ideia": [P("As três demonstrações são uma só história. O **lucro** da DRE vai para os **lucros acumulados** do patrimônio líquido (menos os dividendos). O **caixa final** da DFC é o **caixa** do balanço. CAPEX e depreciação movem o imobilizado; dívida nova e amortização movem o passivo.",
                    "The three statements are one story. The income statement's **profit** goes to **retained earnings** in equity (minus dividends). The cash flow statement's **closing cash** is the balance sheet's **cash**. CAPEX and depreciation move fixed assets; new debt and repayments move liabilities."),
                  P("Se tudo está ligado, o balanço fecha sozinho todo mês. A checagem **ativo − (passivo + PL) = 0** é o alarme do modelo integrado. Mas atenção: um erro que mexe nos dois lados ao mesmo tempo não acende a checagem.",
                    "If everything is linked, the balance sheet balances by itself every month. The check **assets − (liabilities + equity) = 0** is the integrated model's alarm. But beware: an error that moves both sides at once won't light the check.")],
        "termos": [
            termo("Lucros acumulados", "Retained earnings", "Lucros que ficaram na empresa: saldo anterior + lucro do período − dividendos.", "Profits kept in the company: previous balance + period profit − dividends.",
                  "A poupança que cresce com o que sobra do salário, menos o que você saca.", "Savings that grow with what's left of your salary, minus what you withdraw.",
                  "30 mil + lucro de 30 mil − dividendos de 12 mil = 48 mil.", "30k + 30k profit − 12k dividends = 48k."),
            termo("Dividendos", "Dividends", "Parte do lucro paga aos sócios. Sai do caixa e do patrimônio; não é despesa da DRE.", "Part of the profit paid to owners. It leaves cash and equity; it isn't an income-statement expense.",
                  "A mesada que sai do que a família guardou.", "Pocket money taken from what the family saved."),
            termo("Modelo integrado", "Integrated model", "Modelo em que DRE, balanço e fluxo de caixa são calculados uns a partir dos outros.", "A model in which the income statement, balance sheet and cash flow are calculated from one another.",
                  "Uma planilha de casa em que o extrato, o orçamento e a poupança se conferem.", "A household sheet in which the bank statement, budget and savings check each other."),
        ],
        "exemplo": {
            "contexto": P("Uma loja abre o ano com **caixa de R$ 10 mil** e **lucros acumulados de R$ 10 mil**. No ano, lucra **R$ 6 mil**, tudo em dinheiro, e paga **R$ 2 mil** de dividendos.", "A shop starts the year with **R$ 10k cash** and **R$ 10k retained earnings**. In the year it makes **R$ 6k profit**, all in cash, and pays **R$ 2k** of dividends."),
            "passos": [P("DFC: caixa final = 10 + 6 − 2 = **R$ 14 mil**.", "Cash flow: closing cash = 10 + 6 − 2 = **R$ 14k**."),
                       P("Balanço, ativo: caixa sobe 4 mil. PL: lucros acumulados = 10 + 6 − 2 = **R$ 14 mil**, também sobe 4 mil.", "Balance sheet, assets: cash rises 4k. Equity: retained earnings = 10 + 6 − 2 = **R$ 14k**, also up 4k."),
                       P("Os dois lados subiram igual: **fecha**.", "Both sides rose equally: **it balances**.")],
            "conclusao": P("Cada fato aparece em duas pontas. O modelo integrado só calcula as duas a partir da mesma entrada.", "Each event shows up at two ends. The integrated model just calculates both from the same input."),
        },
        "confira": {
            "pergunta": P("A empresa pagou R$ 5 mil de dividendos. O que acontece?", "The company paid R$ 5k of dividends. What happens?"),
            "opcoes": [op("Caixa cai 5 mil e lucros acumulados caem 5 mil", "Cash falls 5k and retained earnings fall 5k", True, "Isso: os dois lados do balanço caem juntos.", "Right: both sides of the balance sheet fall together."),
                       op("O lucro da DRE cai 5 mil, porque dividendo é uma despesa", "Income-statement profit falls 5k, because dividends are an expense", False, "Dividendo é destino do lucro, não despesa.", "A dividend is where profit goes, not an expense."),
                       op("Só o caixa cai", "Only cash falls", False, "Aí o balanço não fecharia: o PL também cai.", "Then the balance sheet wouldn't balance: equity falls too.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("Onde cada número da Lavanderia Bolha termina no **balanço de fim de ano**?", "Where does each Lavanderia Bolha number end up on the **year-end balance sheet**?")],
            "bancada": {"tipo": "classificar", "titulo": P("Os fios entre as demonstrações", "The threads between the statements"), "categorias": LIGA, "itens": [
                {"texto": P("**Lucro do ano** (DRE)", "**Profit for the year** (income statement)"), "certa": "l", "fb": P("O lucro vai para os lucros acumulados, no patrimônio líquido.", "Profit goes to retained earnings, in equity.")},
                {"texto": P("**Caixa final** da DFC", "**Closing cash** from the cash flow statement"), "certa": "a", "fb": P("É o caixa do balanço: ativo.", "It's the balance sheet's cash: an asset.")},
                {"texto": P("**CAPEX** do ano menos a **depreciação**", "The year's **CAPEX** minus **depreciation**"), "certa": "a", "fb": P("Movem o imobilizado: ativo.", "They move fixed assets: assets.")},
                {"texto": P("**Empréstimo novo** recebido", "**New loan** received"), "certa": "p", "fb": P("Aumenta a dívida: passivo (e o caixa, no ativo).", "It increases debt: liabilities (and cash, in assets).")},
                {"texto": P("**Dividendos** pagos aos sócios", "**Dividends** paid to owners"), "certa": "l", "fb": P("Diminuem os lucros acumulados: patrimônio líquido (e o caixa).", "They reduce retained earnings: equity (and cash).")},
            ]},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Lucro e dividendos são assuntos dos sócios.", "Profit and dividends are the owners' business."),
                       P("Caixa e máquinas a empresa tem; empréstimo ela deve.", "Cash and machines the company owns; loans it owes."),
                       P("Exemplo resolvido: lucro e dividendos = PL; caixa final e imobilizado = ativo; empréstimo = passivo.", "Worked example: profit and dividends = equity; closing cash and fixed assets = assets; loan = liabilities.")],
            "regra": P("Lucro − dividendos vai ao PL; caixa final da DFC é o caixa do balanço; CAPEX − depreciação move o imobilizado; dívida move o passivo.", "Profit − dividends goes to equity; the cash flow's closing cash is the balance sheet's cash; CAPEX − depreciation moves fixed assets; debt moves liabilities."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Liguei as três demonstrações da Lavanderia Bolha, mas a checagem acendeu. Conferi as fórmulas três vezes!", "I linked Lavanderia Bolha's three statements, but the check lit up. I checked the formulas three times!")],
            "dados": {"legenda": P("Balanço de abertura · Lavanderia Bolha, em R$", "Opening balance sheet · Lavanderia Bolha, in R$"),
                      "colunas": [P("conta", "account"), P("valor (R$)", "amount (R$)")],
                      "linhas": [[P("caixa", "cash"), 50000], [P("clientes a receber", "receivables"), 40000], [P("imobilizado", "fixed assets"), 100000],
                                 [P("dívida", "debt"), 60000], [P("capital", "capital"), 100000], [P("lucros acumulados", "retained earnings"), 30000]]},
            "previsao": {"pergunta": P("A checagem mostra **+27.000**: o ativo está maior que passivo + PL. O que você suspeita?", "The check shows **+27,000**: assets exceed liabilities + equity. What do you suspect?"),
                         "opcoes": [P("Um saldo de abertura do lado direito digitado a menos", "An opening balance on the right side typed too low"), P("O lucro do ano errado", "The year's profit is wrong"), P("A fórmula do caixa", "The cash formula")], "certa": 0,
                         "explica": P("Se as fórmulas ligam tudo, o erro costuma estar numa entrada usada de um lado só, como um saldo de abertura. 27.000 = 30.000 − 3.000: um zero sumiu nos lucros acumulados iniciais.",
                                      "If the formulas link everything, the error is usually in an input used on one side only, like an opening balance. 27,000 = 30,000 − 3,000: a zero went missing in opening retained earnings.")},
            "bancada": {"tipo": "planilha", "titulo": P("Modelo integrado da Lavanderia Bolha (um ano)", "Lavanderia Bolha's integrated model (one year)"),
                        "instrucao": P("Compare as entradas com o balanço de abertura e corrija a errada até a checagem dar zero.", "Compare the inputs with the opening balance sheet and fix the wrong one until the check shows zero."),
                        "celulas": [cel("B2", "Caixa inicial", "Opening cash", 50000), cel("B3", "Clientes iniciais", "Opening receivables", 40000),
                                    cel("B4", "Imobilizado inicial", "Opening fixed assets", 100000), cel("B5", "Dívida inicial", "Opening debt", 60000),
                                    cel("B6", "Capital", "Capital", 100000), cel("B7", "Lucros acumulados iniciais", "Opening retained earnings", 3000),
                                    cel("B8", "Lucro do ano", "Profit for the year", 30000), cel("B9", "Depreciação", "Depreciation", 10000),
                                    cel("B10", "Aumento de clientes", "Increase in receivables", 8000), cel("B11", "CAPEX", "CAPEX", 25000),
                                    cel("B12", "Empréstimo novo", "New loan", 20000), cel("B13", "Dividendos", "Dividends", 12000),
                                    cel("B14", "Caixa final (DFC)", "Closing cash (cash flow)", formula="=B2+B8+B9-B10-B11+B12-B13"),
                                    cel("B15", "Ativo final", "Closing assets", formula="=B14+B3+B10+B4+B11-B9"),
                                    cel("B16", "Passivo + PL final", "Closing liabilities + equity", formula="=B5+B12+B6+B7+B8-B13"),
                                    cel("B17", "Checagem: ativo − (passivo + PL)", "Check: assets − (liabilities + equity)", formula="=B15-B16", check=True)],
                        "meta": {"tipo": "checks", "valores": {"B7": 30000}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Compare os seis saldos de abertura com o documento.", "Compare the six opening balances with the document."),
                       P("A diferença de 27.000 é 30.000 − 3.000.", "The 27,000 gap is 30,000 − 3,000."),
                       P("Exemplo resolvido: os lucros acumulados iniciais estão 3.000 e deviam ser 30.000. Corrija B7: os dois lados ficam em 228.000.", "Worked example: opening retained earnings are 3,000 and should be 30,000. Fix B7: both sides reach 228,000.")],
            "concluir": P("Caixa final de R$ 65 mil; ativo e passivo + PL de R$ 228 mil. Fecha.", "Closing cash R$ 65k; assets and liabilities + equity R$ 228k. It balances."),
            "regra": P("Num modelo integrado, a checagem do balanço costuma pegar erros de entrada usada de um lado só, como saldos de abertura.", "In an integrated model, the balance check usually catches input errors used on one side only, like opening balances."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Pergunta de auditora: se o Tino tivesse digitado a **depreciação** como 1.000 em vez de 10.000, a checagem acenderia?", "Auditor's question: if Tino had typed **depreciation** as 1,000 instead of 10,000, would the check light up?")],
            "previsao": {"pergunta": P("O que você acha?", "What do you think?"),
                         "opcoes": [P("Sim: qualquer erro acende a luz", "Yes: any single error will light it up"), P("Não, o erro se compensa", "No, the error cancels out")], "certa": 1,
                         "explica": P("A depreciação entra em dois lugares do ativo: soma no caixa e tira do imobilizado. Com 1.000, o caixa cai 9.000 e o imobilizado sobe 9.000: o ativo total não muda e a checagem fica em zero.",
                                      "Depreciation enters two places in assets: it adds to cash and takes from fixed assets. With 1,000, cash falls 9,000 and fixed assets rise 9,000: total assets don't change and the check stays at zero.")},
            "resposta": {"tipo": "escolha", "opcoes": [
                op("Não: o erro mexe em duas contas do ativo e se compensa. A checagem não pega tudo; é preciso conferir entradas com a fonte", "No: the error moves two asset accounts and cancels out. The check doesn't catch everything; inputs must be checked against the source", True,
                   "Isso. Checagem zerada é necessária, não suficiente. Fontes, revisão e testes de sensibilidade completam.", "Right. A zero check is necessary, not sufficient. Sources, review and sensitivity tests complete it."),
                op("Sim: qualquer erro desequilibra o balanço, então a checagem em zero garante que todas as entradas foram digitadas certo", "Yes: any error unbalances the balance sheet, so a check at zero guarantees that every input was typed correctly by the team", False, "Erros que mexem nas duas pontas de um mesmo lado, ou nos dois lados igualmente, passam.", "Errors that move both ends on the same side, or both sides equally, slip through.")]},
            "pistas": [P("Onde a depreciação aparece no modelo? Conte as fórmulas que usam B9.", "Where does depreciation appear in the model? Count the formulas that use B9."),
                       P("Ela soma no caixa final e tira do imobilizado. Os dois são ativo.", "It adds to closing cash and takes from fixed assets. Both are assets."),
                       P("Exemplo resolvido: caixa −9.000 e imobilizado +9.000. Ativo total igual, checagem zero, e o modelo errado.", "Worked example: cash −9,000 and fixed assets +9,000. Same total assets, zero check, and a wrong model.")],
            "regra": P("Checagem zerada não prova que o modelo está certo. Erros que se compensam passam: confira as entradas com as fontes.", "A zero check doesn't prove the model is right. Offsetting errors slip through: check inputs against sources."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: uma rede de padarias tinha **R$ 200 mil** de lucros acumulados, lucrou **R$ 80 mil** no ano e pagou **R$ 30 mil** de dividendos. Quais os **lucros acumulados finais**?",
                       "Committee case: a bakery chain had **R$ 200k** of retained earnings, made **R$ 80k** profit in the year and paid **R$ 30k** of dividends. What are **closing retained earnings**?")],
        "resposta": num(LA_FIM, 0.5, [(280000, 0.5, "Faltou tirar os dividendos pagos.", "The dividends paid still need taking off."),
                                      (310000, 0.5, "Dividendos saem do patrimônio, não entram.", "Dividends leave equity, they don't enter it.")], casas=0, unidade=("R$", "R$")),
        "pistas": [P("Saldo anterior + lucro − dividendos.", "Previous balance + profit − dividends."),
                   P("200 + 80 − 30.", "200 + 80 − 30."),
                   P("Exemplo resolvido: 200.000 + 80.000 − 30.000 = R$ 250.000.", "Worked example: 200,000 + 80,000 − 30,000 = R$ 250,000.")],
        "regra": P("Lucros acumulados finais = iniciais + lucro − dividendos. É o fio entre a DRE e o balanço.", "Closing retained earnings = opening + profit − dividends. It's the thread between the income statement and the balance sheet."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Num modelo integrado, o caixa do balanço deve vir de onde?", "In an integrated model, where should the balance sheet's cash come from?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Do caixa final da DFC, por fórmula", "From the cash flow's closing cash, by formula", True, "Isso: digitar o caixa à mão quebra a integração.", "Right: typing cash by hand breaks the integration."),
                     op("Digitado do extrato do banco, todo fim de mês", "Typed in from the bank statement at every month end", False, "Num modelo de projeção não há extrato futuro; o caixa sai da DFC.", "A projection model has no future statement; cash comes from the cash flow.")]}}],
    "diario": P("Lucro − dividendos vai aos lucros acumulados; caixa final da DFC é o caixa do balanço; CAPEX − depreciação move o imobilizado; dívida move o passivo. A checagem ativo − (passivo + PL) = 0 pega erros de um lado só, mas não pega erros que se compensam: confira as fontes.",
                "Profit − dividends goes to retained earnings; the cash flow's closing cash is the balance sheet's cash; CAPEX − depreciation moves fixed assets; debt moves liabilities. The check assets − (liabilities + equity) = 0 catches one-sided errors but not offsetting ones: check the sources."),
}

# ---------------------------------------------------------------------------------------------------
FCO_BOLHA = 50000 + 12000 - 10000 + 4000
assert FCO_BOLHA == 56000
assert 30000 <= 20000 + 56000 - 40000 + 10000 - 15000 <= 32000 and 20000 + 56000 - 40000 + 10000 - 13999 > 32000 and 20000 + 56000 - 40000 + 10000 - 16001 < 30000
OIF = cats(("o", "Operacional", "Operating"), ("i", "Investimento", "Investing"), ("f", "Financiamento", "Financing"))

dfc = {
    "id": "o-caixa-explicado", "mundo": "11", "quem": "vera",
    "titulo": P("O caixa explicado", "Cash explained"),
    "seo": {"slug": "fluxo-de-caixa-metodo-indireto",
            "titulo": P("Fluxo de caixa pelo método indireto", "Cash flow statement: indirect method"),
            "descricao": P("Aprenda a montar a DFC pelo método indireto: operacional, investimento e financiamento, e a definir dividendos sem furar o caixa mínimo.",
                           "Learn to build the cash flow statement with the indirect method: operating, investing and financing, and to set dividends without breaching minimum cash.")},
    "abertura": P("A Vera pendura três gavetas na Sala de Integração, cada uma com uma etiqueta: Operação, Investimento, Financiamento. “Todo real que entra ou sai da empresa cai numa delas. Quando a gaveta da operação vive vazia, nenhuma das outras salva o negócio por muito tempo”.",
                  "Vera hangs three drawers in the Integration Room, each labelled: Operating, Investing, Financing. “Every real coming in or going out of the company falls into one of them. When the operating drawer is always empty, none of the others saves the business for long”."),
    "licao": {
        "ideia": [P("A DFC pelo **método indireto** parte do lucro e chega ao caixa em três blocos. **Operacional:** lucro + depreciação − aumento do capital de giro. **Investimento:** CAPEX e vendas de ativos. **Financiamento:** dívida tomada ou paga, aportes e dividendos.",
                    "The cash flow statement by the **indirect method** starts from profit and reaches cash in three blocks. **Operating:** profit + depreciation − increase in working capital. **Investing:** CAPEX and asset sales. **Financing:** debt taken or repaid, capital injections and dividends."),
                  P("A soma dos três é a **variação do caixa** do período. Um negócio saudável gera caixa na operação; se ele vive de financiamento, a pergunta é até quando.",
                    "The sum of the three is the period's **change in cash**. A healthy business generates cash from operations; if it lives off financing, the question is for how long."),
                  P("**O que muda em 2027:** com o IFRS 18 (no Brasil, CPC 51), obrigatório para exercícios iniciados a partir de 1º de janeiro de 2027, o método indireto parte do **lucro operacional**. Em empresas não financeiras, juros pagos vão para financiamento; juros e dividendos recebidos, para investimento. Aqui usamos a forma comum até 2026, que parte do lucro do ano.",
                    "**What changes in 2027:** under IFRS 18 (CPC 51 in Brazil), mandatory for financial years starting on or after 1 January 2027, the indirect method starts from **operating profit**. In non-financial companies, interest paid goes to financing; interest and dividends received go to investing. Here we use the common form up to 2026, which starts from the year's profit.")],
        "termos": [
            termo("Fluxo operacional (FCO)", "Operating cash flow", "Caixa gerado pela atividade do dia a dia.", "Cash generated by day-to-day activity.",
                  "O que sobra do salário depois das contas da casa.", "What's left of your salary after the household bills.",
                  "50 + 12 − 10 + 4 = R$ 56 mil.", "50 + 12 − 10 + 4 = R$ 56k."),
            termo("Fluxo de investimento", "Investing cash flow", "Compra e venda de ativos de longo prazo.", "Buying and selling long-term assets.",
                  "Comprar ou vender um carro.", "Buying or selling a car."),
            termo("Fluxo de financiamento", "Financing cash flow", "Dinheiro de e para quem financia a empresa: bancos e sócios.", "Money from and to those who fund the company: banks and owners.",
                  "Pegar um empréstimo ou devolver dinheiro aos pais.", "Taking a loan or paying your parents back."),
            termo("Caixa mínimo", "Minimum cash", "Saldo que a empresa decide nunca furar, para aguentar imprevistos.", "A balance the company decides never to breach, to absorb surprises.",
                  "A reserva de emergência da casa.", "The household's emergency fund.",
                  "R$ 30 mil na Lavanderia Bolha.", "R$ 30k at Lavanderia Bolha."),
        ],
        "exemplo": {
            "contexto": P("Num ano: lucro **R$ 40 mil**, depreciação **R$ 10 mil**, estoque **subiu R$ 5 mil**, CAPEX **R$ 30 mil**, empréstimo novo **R$ 15 mil**.", "In a year: profit **R$ 40k**, depreciation **R$ 10k**, inventory **rose R$ 5k**, CAPEX **R$ 30k**, new loan **R$ 15k**."),
            "passos": [P("Operacional = 40 + 10 − 5 = **R$ 45 mil**.", "Operating = 40 + 10 − 5 = **R$ 45k**."),
                       P("Investimento = **−R$ 30 mil**. Financiamento = **+R$ 15 mil**.", "Investing = **−R$ 30k**. Financing = **+R$ 15k**."),
                       P("Variação do caixa = 45 − 30 + 15 = **+R$ 30 mil**.", "Change in cash = 45 − 30 + 15 = **+R$ 30k**.")],
            "conclusao": P("A operação pagou o investimento com sobra; o empréstimo engordou o caixa. É uma história boa de contar ao comitê.", "Operations paid for the investment with room to spare; the loan fattened cash. It's a good story to tell the committee."),
        },
        "confira": {
            "pergunta": P("A empresa vendeu um caminhão velho por R$ 20 mil. Em que bloco da DFC isso entra?", "The company sold an old truck for R$ 20k. Which cash flow block does that go in?"),
            "opcoes": [op("Investimento", "Investing", True, "Isso: venda de ativo de longo prazo.", "Right: sale of a long-term asset."),
                       op("Operacional", "Operating", False, "Vender caminhão não é o negócio do dia a dia.", "Selling a truck isn't the day-to-day business."),
                       op("Financiamento", "Financing", False, "Não veio de banco nem de sócio.", "It didn't come from a bank or an owner.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("Cada movimento da Lavanderia Bolha vai para que gaveta da DFC?", "Which cash flow drawer does each Lavanderia Bolha movement go in?")],
            "bancada": {"tipo": "classificar", "titulo": P("As três gavetas do caixa", "The three cash drawers"), "categorias": OIF, "itens": [
                {"texto": P("**Lucro** do ano", "The year's **profit**"), "certa": "o", "fb": P("O ponto de partida do bloco operacional.", "The starting point of the operating block.")},
                {"texto": P("**Aumento do estoque** de sabão", "**Increase in** detergent **inventory**"), "certa": "o", "fb": P("Capital de giro: operacional.", "Working capital: operating.")},
                {"texto": P("**Compra de máquina** de lavar industrial", "**Buying** an industrial washing **machine**"), "certa": "i", "fb": P("CAPEX: investimento.", "CAPEX: investing.")},
                {"texto": P("**Venda de uma secadora** usada", "**Selling** a used **dryer**"), "certa": "i", "fb": P("Venda de ativo de longo prazo: investimento.", "Sale of a long-term asset: investing.")},
                {"texto": P("**Empréstimo** recebido do banco", "**Loan** received from the bank"), "certa": "f", "fb": P("Dinheiro de quem financia: financiamento.", "Money from a funder: financing.")},
                {"texto": P("**Dividendos** pagos aos sócios", "**Dividends** paid to owners"), "certa": "f", "fb": P("Dinheiro devolvido a quem financia: financiamento.", "Money returned to funders: financing.")},
            ]},
            "resposta": {"tipo": "meta"},
            "pistas": [P("É o dia a dia do negócio, um ativo de longo prazo ou dinheiro de/para bancos e sócios?", "Is it day-to-day business, a long-term asset, or money from/to banks and owners?"),
                       P("Comprar e vender máquinas é investimento, mesmo vendendo.", "Buying and selling machines is investing, even when selling."),
                       P("Exemplo resolvido: lucro e estoque = operacional; máquina e secadora = investimento; empréstimo e dividendos = financiamento.", "Worked example: profit and inventory = operating; machine and dryer = investing; loan and dividends = financing.")],
            "regra": P("Operacional é o dia a dia; investimento, ativos de longo prazo; financiamento, bancos e sócios.", "Operating is day to day; investing, long-term assets; financing, banks and owners."),
        },
        {
            "quem": "fox",
            "pergunta": [P("No ano seguinte, a Lavanderia lucrou **R$ 50 mil**, depreciou **R$ 12 mil**, os **clientes a receber subiram R$ 10 mil** e os **fornecedores subiram R$ 4 mil**. Qual o **fluxo operacional**?",
                           "The next year, the Laundry made **R$ 50k** profit, depreciated **R$ 12k**, **receivables rose R$ 10k** and **payables rose R$ 4k**. What is **operating cash flow**?")],
            "resposta": num(FCO_BOLHA, 0.5, [(76000, 0.5, "Clientes que sobem tiram caixa: −10, não +10.", "Rising receivables take cash: −10, not +10."),
                                             (48000, 0.5, "Fornecedores que sobem dão caixa: +4, não −4.", "Rising payables give cash: +4, not −4."),
                                             (62000, 0.5, "Faltou o capital de giro.", "Working capital is missing.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Lucro + depreciação, depois o giro.", "Profit + depreciation, then working capital."),
                       P("Ativo que sobe tira; passivo que sobe dá.", "A rising asset takes; a rising liability gives."),
                       P("Exemplo resolvido: 50.000 + 12.000 − 10.000 + 4.000 = R$ 56.000.", "Worked example: 50,000 + 12,000 − 10,000 + 4,000 = R$ 56,000.")],
            "regra": P("Fluxo operacional = lucro + depreciação − aumento dos ativos de giro + aumento dos passivos de giro.", "Operating cash flow = profit + depreciation − increase in working-capital assets + increase in working-capital liabilities."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Os sócios querem dividendos iguais ao lucro, **R$ 50 mil**! Tem lucro, então tem dinheiro, né?", "The owners want dividends equal to profit, **R$ 50k**! There's profit, so there's money, right?")],
            "previsao": {"pergunta": P("Com caixa inicial de R$ 20 mil, FCO de R$ 56 mil, CAPEX de R$ 40 mil e empréstimo de R$ 10 mil, dá para pagar R$ 50 mil de dividendos mantendo R$ 30 mil de caixa mínimo?", "With R$ 20k opening cash, R$ 56k operating flow, R$ 40k CAPEX and a R$ 10k loan, can R$ 50k of dividends be paid while keeping R$ 30k minimum cash?"),
                         "opcoes": [P("Sim", "Yes"), P("Não, cabem bem menos", "No, much less fits")], "certa": 1,
                         "explica": P("Antes dos dividendos, o caixa termina em 20 + 56 − 40 + 10 = R$ 46 mil. Para sobrar 30 mil, cabem só uns R$ 16 mil.", "Before dividends, cash ends at 20 + 56 − 40 + 10 = R$ 46k. To keep 30k, only about R$ 16k fits.")},
            "bancada": {"tipo": "planilha", "titulo": P("DFC do ano da Lavanderia Bolha", "Lavanderia Bolha's cash flow for the year"),
                        "instrucao": P("Mude **só os dividendos** até o caixa final ficar entre R$ 30 mil e R$ 32 mil.", "Change **only dividends** until closing cash is between R$ 30k and R$ 32k."),
                        "celulas": [cel("B2", "Caixa inicial", "Opening cash", 20000), cel("B3", "Fluxo operacional", "Operating cash flow", 56000),
                                    cel("B4", "CAPEX", "CAPEX", 40000), cel("B5", "Empréstimo novo", "New loan", 10000), cel("B6", "Dividendos", "Dividends", 50000),
                                    cel("B7", "Fluxo de investimento", "Investing cash flow", formula="=-B4"),
                                    cel("B8", "Fluxo de financiamento", "Financing cash flow", formula="=B5-B6"),
                                    cel("B9", "Variação do caixa", "Change in cash", formula="=B3+B7+B8"),
                                    cel("B10", "Caixa final", "Closing cash", formula="=B2+B9")],
                        "editaveis": ["B6"], "saida": "B10",
                        "meta": {"tipo": "alvo", "celula": "B10", "min": 30000, "max": 32000}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Cabem uns R$ 15 mil. O que limita os dividendos?", "About R$ 15k fits. What limits dividends?"), "opcoes": [
                op("O caixa, depois da operação, dos investimentos e da reserva mínima, não o lucro", "Cash, after operations, investments and the minimum reserve, not profit", True,
                   "Isso. Lucro é competência; dividendo é dinheiro. O modelo mostra quanto cabe.", "Right. Profit is accrual; a dividend is money. The model shows how much fits."),
                op("O lucro do período: se a DRE mostra R$ 50 mil, tudo isso pode ser distribuído aos sócios", "Profit for the period: if the income statement shows R$ 50k, it can all be paid out", False, "Com R$ 50 mil, o caixa terminaria negativo.", "With R$ 50k, cash would end negative."),
                op("Nada limita: o banco cobre", "Nothing limits it: the bank covers it", False, "Pegar dívida para pagar dividendo é uma escolha arriscada, não um detalhe.", "Borrowing to pay dividends is a risky choice, not a detail.")]},
            "pistas": [P("Caixa final = inicial + operacional − CAPEX + empréstimo − dividendos.", "Closing cash = opening + operating − CAPEX + loan − dividends."),
                       P("Sem dividendos, o caixa final seria R$ 46 mil.", "Without dividends, closing cash would be R$ 46k."),
                       P("Exemplo resolvido: 46.000 − 15.000 = R$ 31.000. Digite 15000.", "Worked example: 46,000 − 15,000 = R$ 31,000. Type 15000.")],
            "regra": P("Variação do caixa = operacional + investimento + financiamento. Dividendos dependem do caixa disponível, não do lucro. No Brasil, desde janeiro de 2026, se a empresa paga mais de R$ 50 mil de dividendos no mês à mesma pessoa física, retém 10% de imposto sobre o total pago (Lei 15.270/2025; há exceções, como lucros até 2025 com distribuição aprovada até 31/12/2025).", "Change in cash = operating + investing + financing. Dividends depend on available cash, not profit. In Brazil, since January 2026, a company paying the same individual more than R$ 50k of dividends in a month withholds 10% tax on the total paid (Law 15,270/2025; there are exceptions, such as profits up to 2025 whose distribution was approved by 31 Dec 2025)."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Uma startup mostra **fluxo operacional negativo** há três anos, investimento pequeno e **financiamento muito positivo** (rodadas de aporte). O comitê pergunta: o que isso diz?",
                       "A startup shows **negative operating cash flow** for three years, small investing and **very positive financing** (funding rounds). The committee asks: what does that say?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("A operação ainda consome caixa e o negócio depende de novos aportes; a pergunta é quando a operação se paga", "Operations still consume cash and the business depends on new funding; the question is when operations pay for themselves", True,
               "Isso. Pode ser normal numa fase, mas o modelo precisa mostrar o caminho até o fluxo operacional positivo.", "Right. It can be normal for a phase, but the model must show the path to positive operating cash flow."),
            op("Está ótimo: o caixa está subindo, e não importa de onde vem o dinheiro, desde que o saldo final seja maior", "It's great: cash is rising, and it doesn't matter where the money comes from, as long as the closing balance is higher", False, "O caixa sobe pelo dinheiro dos sócios, não pela operação.", "Cash rises from the owners' money, not from operations."),
            op("A empresa está investindo demais", "The company is investing too much", False, "O investimento é pequeno; quem consome é a operação.", "Investing is small; operations are the consumer.")]},
        "pistas": [P("Qual gaveta enche e qual esvazia?", "Which drawer fills and which empties?"),
                   P("Financiamento positivo = dinheiro de bancos ou sócios entrando.", "Positive financing = money from banks or owners coming in."),
                   P("Exemplo resolvido: a operação tira caixa e os sócios repõem. Sustentável só enquanto houver aporte ou até a operação virar.", "Worked example: operations take cash and owners refill it. Sustainable only while funding lasts or until operations turn.")],
        "regra": P("Ler a DFC é ler de onde o dinheiro vem: operação, venda de ativos ou financiadores. Só a operação se sustenta sozinha.", "Reading the cash flow is reading where the money comes from: operations, asset sales or funders. Only operations sustain themselves."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Pagamento de dividendos entra em que bloco da DFC?", "Which cash flow block do dividend payments go in?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Financiamento", "Financing", True, "Isso: dinheiro devolvido aos sócios.", "Right: money returned to owners."),
                     op("Operacional", "Operating", False, "Dividendo não é o dia a dia do negócio.", "A dividend isn't day-to-day business.")]}}],
    "diario": P("DFC indireta: operacional (lucro + depreciação − aumento do giro), investimento (CAPEX, venda de ativos) e financiamento (dívida, aportes, dividendos); a soma é a variação do caixa. Dividendo depende do caixa disponível acima do mínimo, não do lucro.",
                "Indirect cash flow: operating (profit + depreciation − increase in working capital), investing (CAPEX, asset sales) and financing (debt, capital, dividends); the sum is the change in cash. Dividends depend on cash available above the minimum, not on profit."),
}

# ===================================================================================================
# MUNDO 12 · PLANNING
# ===================================================================================================
VAR_PCT = (184000 / 200000 - 1) * 100
assert abs(VAR_PCT + 8) < 1e-9
VAR_TOTAL = 8800 * 21 - 10000 * 20
VAR_VOL = (8800 - 10000) * 20
VAR_PRECO = (21 - 20) * 8800
assert VAR_TOTAL == VAR_VOL + VAR_PRECO == -15200 and VAR_PRECO == 8800
assert VAR_TOTAL - VAR_VOL - (21 - 20) * 10000 == -1200
FLEX = 60000 / 10000 * 11500
assert FLEX == 69000

orcado = {
    "id": "orcado-contra-realizado", "mundo": "12", "quem": "fox",
    "titulo": P("Orçado contra realizado", "Budget against actuals"),
    "seo": {"slug": "orcado-x-realizado-analise-de-variacoes",
            "titulo": P("Orçado x realizado: variações", "Budget vs actuals: variance analysis"),
            "descricao": P("Aprenda a comparar orçado e realizado: variação favorável e desfavorável, efeito volume e efeito preço, e orçamento flexível, com casos fictícios.",
                           "Learn to compare budget and actuals: favourable and adverse variances, volume and price effects, and the flexible budget, with fictional cases.")},
    "abertura": P("A Sala de Planejamento tem um calendário enorme com duas cores de alfinete: azul para o que foi planejado, cobre para o que aconteceu. A Fox aponta março, onde os alfinetes se afastam: “A diferença não é culpa de ninguém ainda. Primeiro a gente explica de onde ela veio”.",
                  "The Planning Room has a huge calendar with two colours of pin: blue for what was planned, copper for what happened. Fox points at March, where the pins drift apart: “The gap isn't anyone's fault yet. First we explain where it came from”."),
    "licao": {
        "ideia": [P("O **orçamento** é o plano acordado para o ano. Todo mês, o **realizado** é comparado com ele, e a diferença é a **variação**: favorável quando ajuda o lucro, desfavorável quando atrapalha.",
                    "The **budget** is the agreed plan for the year. Every month, **actuals** are compared with it, and the difference is the **variance**: favourable when it helps profit, adverse when it hurts."),
                  P("Uma variação de receita se explica em duas partes: **efeito volume** = (volume real − orçado) × preço orçado; **efeito preço** = (preço real − orçado) × volume real. As duas somam a variação total.",
                    "A revenue variance is explained in two parts: **volume effect** = (actual − budget volume) × budget price; **price effect** = (actual − budget price) × actual volume. The two add up to the total variance.")],
        "termos": [
            termo("Orçamento", "Budget", "O plano financeiro acordado para um período, usado como referência.", "The agreed financial plan for a period, used as a reference.",
                  "Quanto a família planeja gastar com mercado no mês.", "How much the family plans to spend on groceries in the month.",
                  "R$ 200 mil de receita orçada para março.", "R$ 200k of budgeted revenue for March."),
            termo("Variação", "Variance", "Realizado menos orçado. Favorável se melhora o lucro; desfavorável se piora.", "Actual minus budget. Favourable if it improves profit; adverse if it worsens it.",
                  "Gastou R$ 50 a menos no mercado: variação favorável.", "Spent R$ 50 less on groceries: a favourable variance."),
            termo("Efeito volume e efeito preço", "Volume and price effects", "As duas partes de uma variação de receita: quanto veio de vender mais ou menos, e quanto de vender mais caro ou mais barato.", "The two parts of a revenue variance: how much came from selling more or less, and how much from selling dearer or cheaper.",
                  "Gastou mais no mercado porque comprou mais ou porque os preços subiram?", "Did you spend more on groceries because you bought more or because prices rose?"),
            termo("Orçamento flexível", "Flexible budget", "O orçamento refeito com o volume real, para comparar custos de forma justa.", "The budget redone at actual volume, to compare costs fairly.",
                  "Se vieram mais convidados à festa, o gasto com comida tinha que subir.", "If more guests came to the party, food spending had to rise."),
        ],
        "exemplo": {
            "contexto": P("Orçado: **1.000 unidades a R$ 50**. Realizado: **1.100 unidades a R$ 48**.", "Budget: **1,000 units at R$ 50**. Actual: **1,100 units at R$ 48**."),
            "passos": [P("Variação total = 1.100 × 48 − 1.000 × 50 = 52.800 − 50.000 = **+R$ 2.800**.", "Total variance = 1,100 × 48 − 1,000 × 50 = 52,800 − 50,000 = **+R$ 2,800**."),
                       P("Efeito volume = (1.100 − 1.000) × 50 = **+R$ 5.000**.", "Volume effect = (1,100 − 1,000) × 50 = **+R$ 5,000**."),
                       P("Efeito preço = (48 − 50) × 1.100 = **−R$ 2.200**. Soma: 5.000 − 2.200 = 2.800.", "Price effect = (48 − 50) × 1,100 = **−R$ 2,200**. Sum: 5,000 − 2,200 = 2,800.")],
            "conclusao": P("A receita bateu o orçamento, mas o preço caiu. Talvez o desconto tenha comprado o volume. Sem a decomposição, essa história some.", "Revenue beat the budget, but the price fell. Maybe the discount bought the volume. Without the breakdown, that story disappears."),
        },
        "confira": {
            "pergunta": P("Custo orçado de R$ 30 mil, realizado de R$ 33 mil. A variação é…", "Budgeted cost R$ 30k, actual R$ 33k. The variance is…"),
            "opcoes": [op("R$ 3 mil desfavorável", "R$ 3k adverse", True, "Isso: custo acima do plano piora o lucro.", "Right: cost above plan worsens profit."),
                       op("R$ 3 mil favorável", "R$ 3k favourable", False, "Custo maior que o orçado atrapalha o lucro.", "Cost above budget hurts profit."),
                       op("10% favorável", "10% favourable", False, "É 10%, mas desfavorável.", "It's 10%, but adverse.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("A Praça Aurora orçou **R$ 200 mil** de receita para março e realizou **R$ 184 mil**. Qual a **variação em %**? (Use sinal.)", "Praça Aurora budgeted **R$ 200k** of revenue for March and achieved **R$ 184k**. What is the **variance in %**? (Use a sign.)")],
            "resposta": num(VAR_PCT, 0.05, [(8, 0.05, "O valor está certo, mas a receita ficou abaixo do plano: sinal negativo.", "The amount is right, but revenue fell short of plan: negative sign."),
                                            (-8.7, 0.05, "Você dividiu pelo realizado. A base é o orçado.", "You divided by actuals. The base is the budget.")], casas=1, unidade=("%", "%")),
            "pistas": [P("Variação = realizado ÷ orçado − 1.", "Variance = actual ÷ budget − 1."),
                       P("184 ÷ 200 = ?", "184 ÷ 200 = ?"),
                       P("Exemplo resolvido: 184 ÷ 200 = 0,92; 0,92 − 1 = −8%.", "Worked example: 184 ÷ 200 = 0.92; 0.92 − 1 = −8%.")],
            "regra": P("Variação % = realizado ÷ orçado − 1, sempre com o orçado como base.", "Variance % = actual ÷ budget − 1, always with the budget as the base."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Decompus a variação do quiosque em volume e preço, mas a checagem diz que as partes não somam o total. Que chato!", "I broke the kiosk's variance into volume and price, but the check says the parts don't add up to the total. How annoying!")],
            "previsao": {"pergunta": P("Orçado: 10.000 pedidos a R$ 20. Realizado: 8.800 a R$ 21. O efeito preço deve usar que volume?", "Budget: 10,000 orders at R$ 20. Actual: 8,800 at R$ 21. Which volume should the price effect use?"),
                         "opcoes": [P("O volume orçado (10.000)", "Budget volume (10,000)"), P("O volume real (8.800)", "Actual volume (8,800)")], "certa": 1,
                         "explica": P("O efeito volume já usa o preço orçado; o efeito preço usa o volume real. Assim as duas partes somam exatamente a variação total.", "The volume effect already uses budget price; the price effect uses actual volume. That way the two parts add up exactly to the total variance.")},
            "bancada": {"tipo": "planilha", "titulo": P("Variação de receita do quiosque, em março", "Kiosk revenue variance, March"),
                        "instrucao": P("Selecione a célula com a fórmula errada e confirme.", "Select the cell with the wrong formula and confirm."),
                        "mostrarFormulas": True,
                        "celulas": [cel("B2", "Pedidos orçados", "Budget orders", 10000, fmt="int"), cel("B3", "Preço orçado", "Budget price", 20),
                                    cel("B4", "Pedidos realizados", "Actual orders", 8800, fmt="int"), cel("B5", "Preço realizado", "Actual price", 21),
                                    cel("B6", "Receita orçada", "Budget revenue", formula="=B2*B3"), cel("B7", "Receita realizada", "Actual revenue", formula="=B4*B5"),
                                    cel("B8", "Variação total", "Total variance", formula="=B7-B6"),
                                    cel("B9", "Efeito volume", "Volume effect", formula="=(B4-B2)*B3"),
                                    cel("B10", "Efeito preço", "Price effect", formula="=(B5-B3)*B2"),
                                    cel("B11", "Checagem: total − volume − preço", "Check: total − volume − price", formula="=B8-B9-B10", check=True)],
                        "meta": {"tipo": "clicar", "certa": "B10", "fbs": {
                            "B9": P("Volume real menos orçado, ao preço orçado: está certo.", "Actual minus budget volume, at budget price: that's right."),
                            "B8": P("Realizado menos orçado: certo.", "Actual minus budget: right."),
                            "B11": P("A checagem está certa: é ela que mostra o problema.", "The check is right: it's what shows the problem.")}}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Ligue “Mostrar fórmulas” e compare os volumes usados em B9 e B10.", "Turn on “Show formulas” and compare the volumes used in B9 and B10."),
                       P("O efeito preço deveria multiplicar pelo volume real (B4).", "The price effect should multiply by actual volume (B4)."),
                       P("Exemplo resolvido: B10 usa B2 (orçado). Devia ser =(B5−B3)*B4.", "Worked example: B10 uses B2 (budget). It should be =(B5−B3)*B4.")],
            "concluir": P("Com o volume real, o efeito preço é +8.800 e o efeito volume −24.000: somam os −15.200 da variação total.", "With actual volume, the price effect is +8,800 and the volume effect −24,000: they add to the −15,200 total variance."),
            "regra": P("Efeito volume ao preço orçado; efeito preço ao volume real. A checagem garante que as partes somam o total.", "Volume effect at budget price; price effect at actual volume. The check ensures the parts add to the total."),
        },
        {
            "quem": "vera",
            "pergunta": [P("Com a fórmula certa: preço real **R$ 21**, orçado **R$ 20**, **8.800** pedidos reais. Qual o **efeito preço**?", "With the right formula: actual price **R$ 21**, budget **R$ 20**, **8,800** actual orders. What is the **price effect**?")],
            "resposta": num(VAR_PRECO, 0.5, [(10000, 0.5, "Esse usa o volume orçado. Use o real.", "That uses budget volume. Use actual."),
                                             (-15200, 0.5, "Essa é a variação total. O efeito preço é só uma parte dela.", "That's the total variance. The price effect is only part of it.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("(preço real − orçado) × volume real.", "(actual − budget price) × actual volume."),
                       P("(21 − 20) × 8.800.", "(21 − 20) × 8,800."),
                       P("Exemplo resolvido: 1 × 8.800 = +R$ 8.800, favorável.", "Worked example: 1 × 8,800 = +R$ 8,800, favourable.")],
            "regra": P("A decomposição conta a história: aqui o preço ajudou e o volume derrubou a receita.", "The breakdown tells the story: here price helped and volume pulled revenue down."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: o orçamento previa **R$ 60 mil de insumos para 10.000 pedidos**. Vieram **11.500 pedidos** e o custo real foi **R$ 66 mil**. Quanto o **orçamento flexível** previa de custo para o volume real?",
                       "Committee case: the budget planned **R$ 60k of ingredients for 10,000 orders**. **11,500 orders** came and actual cost was **R$ 66k**. How much cost did the **flexible budget** expect at actual volume?")],
        "resposta": num(FLEX, 0.5, [(60000, 0.5, "Esse é o orçamento original, para 10.000 pedidos. Ajuste ao volume real.", "That's the original budget, for 10,000 orders. Adjust to actual volume."),
                                    (66000, 0.5, "Esse é o custo real. O flexível é o que o plano previa para 11.500.", "That's the actual cost. The flexible budget is what the plan expected for 11,500.")], casas=0, unidade=("R$", "R$")),
        "pistas": [P("Custo orçado por pedido = 60.000 ÷ 10.000.", "Budget cost per order = 60,000 ÷ 10,000."),
                   P("× 11.500 pedidos reais.", "× 11,500 actual orders."),
                   P("Exemplo resolvido: 6 × 11.500 = R$ 69.000. O real de 66 mil ficou R$ 3 mil abaixo: favorável, mesmo acima do orçamento original.", "Worked example: 6 × 11,500 = R$ 69,000. The actual 66k came in R$ 3k below: favourable, even though above the original budget.")],
        "regra": P("Custos variáveis se comparam com o orçamento flexível, ajustado ao volume real. Comparar com o original pune quem vendeu mais.", "Variable costs are compared with the flexible budget, adjusted to actual volume. Comparing with the original punishes whoever sold more."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("Efeito preço se calcula com qual volume?", "Which volume does the price effect use?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("O volume real", "Actual volume", True, "Isso: e o efeito volume usa o preço orçado.", "Right: and the volume effect uses budget price."),
                     op("O volume orçado", "Budget volume", False, "Assim as partes não somam o total.", "Then the parts don't add to the total.")]}}],
    "diario": P("Variação = realizado − orçado (em % sobre o orçado), favorável se ajuda o lucro. Receita: efeito volume = (Vr − Vo) × Po; efeito preço = (Pr − Po) × Vr; somam o total. Custos variáveis se comparam com o orçamento flexível, ajustado ao volume real.",
                "Variance = actual − budget (as % of budget), favourable if it helps profit. Revenue: volume effect = (Va − Vb) × Pb; price effect = (Pa − Pb) × Va; they add to the total. Variable costs are compared with the flexible budget, adjusted to actual volume."),
}

# ---------------------------------------------------------------------------------------------------
FC_ANO = 270000 + 9 * 100000
assert FC_ANO == 1170000
assert 270000 + 9 * 90000 == 1080000
FC_SAZ = 540000 + 6 * 90000 * 1.2
assert abs(FC_SAZ - 1188000) < 1e-6

forecast = {
    "id": "o-forecast-que-rola", "mundo": "12", "quem": "vera",
    "titulo": P("O forecast que rola", "The rolling forecast"),
    "seo": {"slug": "forecast-e-rolling-forecast",
            "titulo": P("Forecast e rolling forecast: aula grátis", "Forecast and rolling forecast: free lesson"),
            "descricao": P("Aprenda a atualizar projeções com o realizado: forecast do ano, ritmo real, sazonalidade e rolling forecast de 12 meses, sem reescrever o orçamento.",
                           "Learn to update projections with actuals: full-year forecast, actual run rate, seasonality and a 12-month rolling forecast, without rewriting the budget.")},
    "abertura": P("Abril na Sala de Planejamento. A Vera vira a primeira folha do calendário e deixa as outras: “O orçamento foi a promessa de dezembro. Três meses depois, a gente sabe mais. O forecast é a melhor estimativa de hoje, sem apagar a promessa”.",
                  "April in the Planning Room. Vera turns the calendar's first page and leaves the rest: “The budget was December's promise. Three months later, we know more. The forecast is today's best estimate, without erasing the promise”."),
    "licao": {
        "ideia": [P("O **forecast** do ano junta o que já aconteceu com o que falta: **forecast = realizado até agora + projeção dos meses restantes**. A projeção usa o que se aprendeu com o realizado, não o orçamento antigo.",
                    "The year's **forecast** combines what has happened with what's left: **forecast = actuals to date + projection of the remaining months**. The projection uses what was learned from actuals, not the old budget."),
                  P("O **rolling forecast** olha sempre a mesma distância para a frente, por exemplo 12 meses: a cada mês fechado, um mês novo entra no fim. O orçamento continua como referência para medir variações.",
                    "The **rolling forecast** always looks the same distance ahead, for example 12 months: each closed month, a new month enters at the end. The budget stays as the reference to measure variances.")],
        "termos": [
            termo("Forecast", "Forecast", "A melhor estimativa atual para o período: realizado + projeção do que falta.", "The current best estimate for the period: actuals + projection of what's left.",
                  "Prever a nota final do ano já sabendo as notas do primeiro bimestre.", "Predicting the final grade already knowing the first term's grades.",
                  "270 mil realizados + 9 meses projetados.", "270k actual + 9 projected months."),
            termo("Run rate", "Run rate", "O ritmo recente, usado para projetar adiante.", "The recent pace, used to project ahead.",
                  "Se você leu 30 páginas por dia esta semana, deve terminar o livro em tantos dias.", "If you read 30 pages a day this week, you'll finish the book in so many days.",
                  "90 mil por mês no 1º trimestre.", "90k a month in Q1."),
            termo("Rolling forecast", "Rolling forecast", "Projeção que sempre cobre os próximos N meses, renovada todo mês.", "A projection that always covers the next N months, renewed every month.",
                  "A previsão do tempo, que sempre mostra os próximos 7 dias.", "The weather forecast, which always shows the next 7 days."),
        ],
        "exemplo": {
            "contexto": P("Uma loja orçou **R$ 120 mil por mês**. Nos 4 primeiros meses vendeu **R$ 440 mil**, 110 mil por mês.", "A shop budgeted **R$ 120k a month**. In the first 4 months it sold **R$ 440k**, 110k a month."),
            "passos": [P("Orçamento do ano = 120 × 12 = **R$ 1,44 milhão**.", "Annual budget = 120 × 12 = **R$ 1.44 million**."),
                       P("Forecast pelo ritmo = 440 + 8 × 110 = **R$ 1,32 milhão**.", "Forecast at run rate = 440 + 8 × 110 = **R$ 1.32 million**."),
                       P("Variação esperada = 1,32 − 1,44 = **−R$ 120 mil**. O orçamento não muda; o forecast mostra o desvio cedo.", "Expected variance = 1.32 − 1.44 = **−R$ 120k**. The budget doesn't change; the forecast shows the gap early.")],
            "conclusao": P("Projetar o resto do ano com o orçamento antigo esconderia o problema até dezembro.", "Projecting the rest of the year with the old budget would hide the problem until December."),
        },
        "confira": {
            "pergunta": P("O realizado veio abaixo do plano. O que acontece com o orçamento?", "Actuals came in below plan. What happens to the budget?"),
            "opcoes": [op("Fica como está; o forecast é que se atualiza", "It stays as is; the forecast is what gets updated", True, "Isso: o orçamento é a régua das variações.", "Right: the budget is the ruler for variances."),
                       op("É reescrito para bater com o realizado", "It's rewritten to match actuals", False, "Aí nunca haveria variação para explicar.", "Then there would never be a variance to explain."),
                       op("É jogado fora", "It's thrown away", False, "Ele segue útil como referência.", "It remains useful as a reference.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("A Praça Aurora realizou **R$ 270 mil** de janeiro a março. Se os outros **9 meses** vierem a **R$ 100 mil** cada, qual o **forecast do ano**?", "Praça Aurora achieved **R$ 270k** from January to March. If the other **9 months** come in at **R$ 100k** each, what is the **full-year forecast**?")],
            "resposta": num(FC_ANO, 0.5, [(1200000, 0.5, "Esse é o orçamento de 12 × 100 mil. O forecast usa o realizado dos três primeiros meses.", "That's the 12 × 100k budget. The forecast uses actuals for the first three months."),
                                          (900000, 0.5, "Faltou somar o realizado.", "Actuals still need adding.")], casas=0, unidade=("R$", "R$")),
            "pistas": [P("Realizado + meses restantes × projeção mensal.", "Actuals + remaining months × monthly projection."),
                       P("270.000 + 9 × 100.000.", "270,000 + 9 × 100,000."),
                       P("Exemplo resolvido: 270.000 + 900.000 = R$ 1.170.000.", "Worked example: 270,000 + 900,000 = R$ 1,170,000.")],
            "regra": P("Forecast = realizado até agora + projeção dos meses restantes.", "Forecast = actuals to date + projection of the remaining months."),
        },
        {
            "quem": "tino",
            "pergunta": [P("Projetei abril a dezembro pelo orçamento: R$ 100 mil por mês. Mas o primeiro trimestre deu só R$ 90 mil por mês...", "I projected April to December from the budget: R$ 100k a month. But the first quarter only did R$ 90k a month...")],
            "previsao": {"pergunta": P("Se o ritmo de 90 mil continuar, o forecast fica acima ou abaixo do orçamento de R$ 1,2 milhão?", "If the 90k pace continues, does the forecast end above or below the R$ 1.2 million budget?"),
                         "opcoes": [P("Acima", "Above"), P("Abaixo, uns R$ 120 mil", "Below, by about R$ 120k"), P("Igual", "Equal")], "certa": 1,
                         "explica": P("270 + 9 × 90 = R$ 1,08 milhão: R$ 120 mil abaixo do orçado. Ver isso em abril dá tempo de agir.", "270 + 9 × 90 = R$ 1.08 million: R$ 120k below budget. Seeing it in April leaves time to act.")},
            "bancada": {"tipo": "planilha", "titulo": P("Forecast do ano da Praça Aurora", "Praça Aurora full-year forecast"),
                        "instrucao": P("Ponha na projeção mensal o **ritmo do realizado** até o forecast ficar exatamente em R$ 1.080.000.", "Put the **actual run rate** in the monthly projection until the forecast is exactly R$ 1,080,000."),
                        "celulas": [cel("B2", "Realizado de janeiro a março", "Actual January to March", 270000), cel("B3", "Meses restantes", "Remaining months", 9, fmt="int", entrada=False),
                                    cel("B4", "Projeção mensal de abril a dezembro", "Monthly projection April to December", 100000),
                                    cel("B5", "Forecast do ano", "Full-year forecast", formula="=B2+B3*B4"),
                                    cel("B6", "Orçamento do ano", "Annual budget", 1200000, entrada=False),
                                    cel("B7", "Variação esperada", "Expected variance", formula="=B5-B6")],
                        "editaveis": ["B4"], "saida": "B5",
                        "meta": {"tipo": "alvo", "celula": "B5", "min": 1080000, "max": 1080000}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("O forecast mostra R$ 120 mil abaixo do orçado. O Tino quer mudar o orçamento para 1,08 milhão, para não ter variação. E você?", "The forecast shows R$ 120k below budget. Tino wants to change the budget to 1.08 million, so there's no variance. And you?"), "opcoes": [
                op("Manter o orçamento e mostrar a variação esperada, com as ações para reduzi-la", "Keep the budget and show the expected variance, with actions to reduce it", True,
                   "Isso. O orçamento é a referência; o forecast avisa cedo e a variação vira plano de ação.", "Right. The budget is the reference; the forecast warns early and the variance becomes an action plan."),
                op("Mudar o orçamento: assim a planilha fica bonita", "Change the budget: that way the sheet looks good", False, "Esconder a variação tira do comitê a chance de agir.", "Hiding the variance takes away the committee's chance to act."),
                op("Voltar a projetar 100 mil por mês, porque é a meta, e esperar o fim do ano para ver", "Go back to projecting 100k a month, because that's the target, and wait for the year end", False, "Meta não é estimativa. O forecast tem que ser a melhor estimativa.", "A target isn't an estimate. The forecast has to be the best estimate.")]},
            "pistas": [P("Qual foi a média mensal do realizado?", "What was actuals' monthly average?"),
                       P("270.000 ÷ 3 meses.", "270,000 ÷ 3 months."),
                       P("Exemplo resolvido: 90.000 por mês; 270.000 + 9 × 90.000 = R$ 1.080.000. Digite 90000.", "Worked example: 90,000 a month; 270,000 + 9 × 90,000 = R$ 1,080,000. Type 90000.")],
            "regra": P("Forecast é a melhor estimativa, não a meta. O orçamento fica como régua para medir a variação.", "The forecast is the best estimate, not the target. The budget stays as the ruler to measure the variance."),
        },
        {
            "quem": "fox",
            "pergunta": [P("No fim de **abril**, a Praça Aurora atualiza o **rolling forecast de 12 meses**. Que meses ele cobre?", "At the end of **April**, Praça Aurora updates its **12-month rolling forecast**. Which months does it cover?")],
            "resposta": {"tipo": "escolha", "opcoes": [
                op("De maio deste ano a abril do ano que vem", "From May this year to April next year", True, "Isso: sempre os próximos 12 meses a partir do último mês fechado.", "Right: always the next 12 months from the last closed month."),
                op("De maio a dezembro deste ano", "From May to December this year", False, "Esse é o resto do ano fiscal. O rolling sempre olha 12 meses à frente.", "That's the rest of the fiscal year. Rolling always looks 12 months ahead."),
                op("De janeiro a dezembro deste ano", "From January to December this year", False, "Esse é o ano-calendário, com meses que já passaram.", "That's the calendar year, including months already past.")]},
            "pistas": [P("O último mês fechado é abril.", "The last closed month is April."),
                       P("Conte 12 meses a partir de maio.", "Count 12 months starting in May."),
                       P("Exemplo resolvido: maio, junho... dezembro (8 meses) + janeiro a abril do ano seguinte (4 meses) = 12.", "Worked example: May, June... December (8 months) + January to April next year (4 months) = 12.")],
            "regra": P("O rolling forecast mantém o horizonte fixo: o que acaba de fechar sai, um mês novo entra no fim.", "The rolling forecast keeps the horizon fixed: what just closed drops out, a new month enters at the end."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: uma escola realizou **R$ 540 mil** no 1º semestre (90 mil por mês). O 2º semestre costuma vender **20% acima** do ritmo do 1º. Qual o **forecast do ano**?", "Committee case: a school achieved **R$ 540k** in the 1st half (90k a month). The 2nd half usually sells **20% above** the 1st half's pace. What is the **full-year forecast**?")],
        "resposta": num(FC_SAZ, 0.5, [(1080000, 0.5, "Assim você ignora a sazonalidade do 2º semestre.", "That ignores the 2nd half's seasonality."),
                                      (648000, 0.5, "Esse é só o 2º semestre. Some o realizado.", "That's only the 2nd half. Add actuals.")], casas=0, unidade=("R$", "R$")),
        "pistas": [P("Ritmo do 2º semestre = 90 mil × 1,2.", "2nd-half pace = 90k × 1.2."),
                   P("Forecast = 540 mil + 6 × ritmo novo.", "Forecast = 540k + 6 × new pace."),
                   P("Exemplo resolvido: 90.000 × 1,2 = 108.000; 540.000 + 6 × 108.000 = R$ 1.188.000.", "Worked example: 90,000 × 1.2 = 108,000; 540,000 + 6 × 108,000 = R$ 1,188,000.")],
        "regra": P("O ritmo do realizado precisa ser ajustado pela sazonalidade dos meses que faltam.", "The actual run rate must be adjusted for the seasonality of the remaining months."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Qual a diferença entre orçamento e forecast?", "What's the difference between budget and forecast?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("O orçamento é o plano acordado; o forecast é a melhor estimativa atual", "The budget is the agreed plan; the forecast is the current best estimate", True, "Isso: um é régua, o outro é bússola.", "Right: one is a ruler, the other a compass."),
                     op("São a mesma coisa com nomes diferentes: os dois mudam a cada mês fechado", "They're the same thing with different names: both change with every closed month", False, "Se fossem, não haveria variação a explicar.", "If they were, there'd be no variance to explain.")]}}],
    "diario": P("Forecast = realizado + projeção do que falta, com o ritmo real ajustado pela sazonalidade. O orçamento fica como régua; o forecast avisa cedo. Rolling forecast: sempre os próximos 12 meses a partir do último mês fechado.",
                "Forecast = actuals + projection of what's left, at the actual pace adjusted for seasonality. The budget stays as the ruler; the forecast warns early. Rolling forecast: always the next 12 months from the last closed month."),
}

# ===================================================================================================
# MUNDO 13 · PROJECT FINANCE
# ===================================================================================================
LAV = [-200000, 50000, 70000, 80000, 90000]
TIR_LAV = tir(LAV) * 100
assert 15.0 < TIR_LAV < 15.2 and abs(vpl(0.151, LAV)) < 300
PRACA = [-300000, 100000, 100000, 100000, 100000]
acum, PB_DESC = 0, None
for t in range(1, 5):
    v = PRACA[t] / 1.12 ** t
    if acum + v >= 300000:
        PB_DESC = t - 1 + (300000 - acum) / v
        break
    acum += v
assert 3.93 < PB_DESC < 3.95

payback = {
    "id": "vpl-tir-e-payback", "mundo": "13", "quem": "fox",
    "titulo": P("VPL, TIR e payback", "NPV, IRR and payback"),
    "seo": {"slug": "payback-simples-e-descontado",
            "titulo": P("Payback simples e descontado", "Simple and discounted payback"),
            "descricao": P("Aprenda a avaliar um projeto com VPL, TIR e payback simples e descontado, e a escolher entre projetos excludentes sem cair na armadilha da TIR.",
                           "Learn to appraise a project with NPV, IRR and simple and discounted payback, and to choose between exclusive projects without falling into the IRR trap.")},
    "abertura": P("O Canteiro de Projetos é a sala mais bagunçada do instituto: maquetes de quiosques, lavanderias e cozinhas, cada uma com uma etiqueta de preço. A Fox limpa uma mesa: “No 1º andar você aprendeu VPL e TIR. Aqui elas viram ferramentas de decisão, junto com a pergunta que todo sócio faz: em quanto tempo o dinheiro volta?”.",
                  "The Projects Yard is the institute's messiest room: models of kiosks, laundries and kitchens, each with a price tag. Fox clears a table: “On the 1st floor you learned NPV and IRR. Here they become decision tools, along with the question every owner asks: how long until the money comes back?”."),
    "licao": {
        "ideia": [P("Três medidas avaliam um projeto. O **VPL** diz quanto valor ele cria a uma taxa exigida. A **TIR** é a taxa em que o VPL zera. O **payback** diz em quanto tempo o investimento volta: o **simples** soma os fluxos como estão; o **descontado** soma os fluxos trazidos a valor presente.",
                    "Three measures appraise a project. **NPV** says how much value it creates at a required rate. **IRR** is the rate at which NPV is zero. **Payback** says how long until the investment returns: **simple** adds flows as they are; **discounted** adds flows brought to present value."),
                  P("Quando os projetos são **excludentes** (só dá para fazer um), vale o **maior VPL**, não a maior TIR. A TIR ignora o tamanho do projeto e pode enganar.",
                    "When projects are **mutually exclusive** (only one can be done), the **highest NPV** wins, not the highest IRR. IRR ignores the project's size and can mislead.")],
        "termos": [
            termo("Payback simples", "Simple payback", "Tempo até a soma dos fluxos pagar o investimento, sem descontar.", "Time until the sum of flows pays back the investment, undiscounted.",
                  "Em quantos meses a economia de luz paga o painel solar.", "How many months the electricity savings take to pay for the solar panel.",
                  "300 mil pagos com 100 mil por ano: 3 anos.", "300k paid with 100k a year: 3 years."),
            termo("Payback descontado", "Discounted payback", "Mesma ideia, somando os fluxos já trazidos a valor presente. Sempre mais longo.", "The same idea, adding flows already brought to present value. Always longer.",
                  "Contar a economia de luz em dinheiro de hoje.", "Counting the electricity savings in today's money."),
            termo("Projetos excludentes", "Mutually exclusive projects", "Opções em que escolher uma elimina as outras.", "Options where choosing one rules out the others.",
                  "Só tem um ponto na praça: ou abre lanchonete, ou sorveteria.", "There's only one spot at the food court: either a diner or an ice-cream shop."),
        ],
        "exemplo": {
            "contexto": P("Um forno de **R$ 30 mil** economiza **R$ 12 mil por ano**, por 4 anos. Taxa exigida de **10% ao ano**.", "A **R$ 30k** oven saves **R$ 12k a year**, for 4 years. Required rate **10% a year**."),
            "passos": [P("Payback simples: 12 + 12 = 24 em 2 anos; faltam 6 de 12 → **2,5 anos**.", "Simple payback: 12 + 12 = 24 in 2 years; 6 of 12 left → **2.5 years**."),
                       P("Valores presentes: 10,91; 9,92; 9,02; 8,20 (mil). Acumulado: 10,91 → 20,83 → 29,85 → 38,05.", "Present values: 10.91; 9.92; 9.02; 8.20 (k). Cumulative: 10.91 → 20.83 → 29.85 → 38.05."),
                       P("Payback descontado: passa dos 30 no 4º ano → **3 + 0,15 ÷ 8,20 ≈ 3,02 anos**. VPL = 38,05 − 30 = **R$ 8,05 mil**.", "Discounted payback: crosses 30 in year 4 → **3 + 0.15 ÷ 8.20 ≈ 3.02 years**. NPV = 38.05 − 30 = **R$ 8.05k**.")],
            "conclusao": P("O payback simples parece mais rápido porque trata um real de daqui a 3 anos como um real de hoje.", "Simple payback looks faster because it treats a real three years out like a real today."),
        },
        "confira": {
            "pergunta": P("Investimento de R$ 90 mil, fluxos de R$ 30 mil por ano. O payback simples é…", "Investment R$ 90k, flows of R$ 30k a year. Simple payback is…"),
            "opcoes": [op("3 anos", "3 years", True, "Isso: 90 ÷ 30.", "Right: 90 ÷ 30."),
                       op("Mais de 3 anos", "More than 3 years", False, "Esse seria o descontado.", "That would be the discounted one."),
                       op("1/3 de ano", "1/3 of a year", False, "Inverteu: investimento ÷ fluxo anual.", "Flipped: investment ÷ annual flow.")],
        },
    },
    "etapas": [
        {
            "quem": "fox",
            "pergunta": [P("A expansão da Praça Aurora investe **R$ 300 mil** e gera **R$ 100 mil por ano** por 4 anos. Qual o **payback simples**, em anos?", "The Praça Aurora expansion invests **R$ 300k** and generates **R$ 100k a year** for 4 years. What is the **simple payback**, in years?")],
            "resposta": num(3, 0.01, [(4, 0.01, "Em 4 anos o projeto já pagou tudo e sobrou 100 mil. Quando os fluxos somam 300 mil?", "By year 4 the project has paid everything with 100k to spare. When do flows add to 300k?")], casas=1, unidade=("anos", "years")),
            "pistas": [P("Quantos anos de 100 mil pagam 300 mil?", "How many years of 100k pay 300k?"),
                       P("Investimento ÷ fluxo anual.", "Investment ÷ annual flow."),
                       P("Exemplo resolvido: 300.000 ÷ 100.000 = 3 anos.", "Worked example: 300,000 ÷ 100,000 = 3 years.")],
            "regra": P("Payback simples = tempo até a soma dos fluxos igualar o investimento. Fácil de explicar e cego para o valor do dinheiro no tempo.", "Simple payback = time until cumulative flows equal the investment. Easy to explain and blind to the time value of money."),
        },
        {
            "quem": "tino",
            "pergunta": [P("A Lavanderia Bolha quer uma segunda loja: **R$ 200 mil** hoje e fluxos crescentes de **R$ 50, 70, 80 e 90 mil**. O banco cobra 15%. Achei a TIR no chute: 20%!", "Lavanderia Bolha wants a second shop: **R$ 200k** today and growing flows of **R$ 50, 70, 80 and 90k**. The bank charges 15%. I guessed the IRR: 20%!")],
            "previsao": {"pergunta": P("A TIR fica acima ou abaixo de 20%?", "Is the IRR above or below 20%?"),
                         "opcoes": [P("Acima", "Above"), P("Perto de 15%", "Close to 15%"), P("Abaixo de 10%", "Below 10%")], "certa": 1,
                         "explica": P("A 15% o VPL quase zera (uns R$ 470): a TIR é cerca de 15,1%. Ela mal passa a taxa do banco.", "At 15% NPV is almost zero (about R$ 470): the IRR is about 15.1%. It barely clears the bank's rate.")},
            "bancada": {"tipo": "fluxo", "fluxos": LAV, "taxa": 10, "taxaMax": 30, "passo": 0.05, "periodo": P("ano", "year"),
                        "titulo": P("Linha do tempo da segunda Lavanderia Bolha", "Second Lavanderia Bolha timeline"),
                        "instrucao": P("Mova a taxa até o VPL ficar perto de zero: essa é a TIR.", "Move the rate until NPV is close to zero: that's the IRR."),
                        "meta": {"tipo": "zero", "tol": 300}},
            "esperarMeta": True,
            "resposta": num(TIR_LAV, 0.06, [(20, 0.05, "Esse foi o chute do Tino. Olhe onde o VPL zera na bancada.", "That was Tino's guess. Look where NPV hits zero on the workbench."),
                                            (15, 0.04, "15% é a taxa do banco. A TIR é um pouco maior: o VPL ainda é positivo ali.", "15% is the bank's rate. IRR is a little higher: NPV is still positive there.")],
                            casas=2, unidade=("% ao ano", "% a year"), pergunta=("Qual a **TIR** do projeto, aproximada?", "What is the project's **IRR**, approximately?")),
            "pistas": [P("Com a taxa baixa, o VPL é positivo. Suba até ele cruzar o zero.", "At a low rate, NPV is positive. Raise it until it crosses zero."),
                       P("A 15% o VPL ainda é positivo, mas pequeno. A 15,5% já fica negativo.", "At 15% NPV is still positive, but small. At 15.5% it turns negative."),
                       P("Exemplo resolvido: o VPL zera perto de 15,1%. Essa é a TIR.", "Worked example: NPV hits zero near 15.1%. That's the IRR.")],
            "regra": P("TIR é a taxa que zera o VPL. Quando ela mal passa a taxa exigida, qualquer premissa um pouco pior derruba o projeto.", "IRR is the rate that zeroes NPV. When it barely clears the required rate, any slightly worse assumption sinks the project."),
        },
        {
            "quem": "vera",
            "pergunta": [P("De volta à Praça Aurora (R$ 300 mil, R$ 100 mil por ano por 4 anos), agora com taxa de **12%**. Qual o **payback descontado**, em anos?", "Back to Praça Aurora (R$ 300k, R$ 100k a year for 4 years), now at **12%**. What is the **discounted payback**, in years?")],
            "resposta": num(PB_DESC, 0.02, [(3, 0.01, "Esse é o simples. Descontados, os fluxos somam menos e demoram mais.", "That's the simple one. Discounted, flows add to less and take longer."),
                                            (4, 0.01, "Quase: no 4º ano o acumulado passa de 300 mil antes do fim do ano.", "Close: in year 4 the cumulative passes 300k before the year ends.")], casas=2, unidade=("anos", "years")),
            "pistas": [P("Traga cada 100 mil a hoje: 100 ÷ 1,12ᵗ.", "Bring each 100k to today: 100 ÷ 1.12ᵗ."),
                       P("Acumulados: 89,3; 169,0; 240,2; 303,7 (mil). Ele passa de 300 no 4º ano.", "Cumulative: 89.3; 169.0; 240.2; 303.7 (k). It passes 300 in year 4."),
                       P("Exemplo resolvido: faltam 300 − 240,2 = 59,8 de um fluxo de 63,6 no ano 4 → 3 + 0,94 ≈ 3,94 anos.", "Worked example: 300 − 240.2 = 59.8 left of a 63.6 flow in year 4 → 3 + 0.94 ≈ 3.94 years.")],
            "regra": P("O payback descontado é sempre mais longo que o simples. Se ele encosta no fim do projeto, o VPL é pequeno e a margem de erro também.", "Discounted payback is always longer than simple. If it nears the project's end, NPV is small and so is the margin for error."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Só há um ponto livre na Praça Aurora. **Projeto A:** VPL de R$ 50 mil, TIR de 30%. **Projeto B:** VPL de R$ 80 mil, TIR de 20%. Taxa exigida de 12%. Qual escolher?", "There's only one free spot at Praça Aurora. **Project A:** NPV R$ 50k, IRR 30%. **Project B:** NPV R$ 80k, IRR 20%. Required rate 12%. Which one?")],
        "resposta": {"tipo": "escolha", "opcoes": [
            op("B: com projetos excludentes, vale o maior VPL, que é o valor criado em reais", "B: with exclusive projects, the highest NPV wins, which is the value created in reais", True,
               "Isso. A TIR maior de A vem de um projeto menor; B cria R$ 30 mil a mais de valor.", "Right. A's higher IRR comes from a smaller project; B creates R$ 30k more value."),
            op("A: a TIR é maior, e a TIR mostra quantos reais cada projeto cria para a empresa", "A: the IRR is higher, and the IRR shows how many reais each project creates for the company", False, "TIR é porcentagem, não diz quanto valor o projeto cria.", "IRR is a percentage; it doesn't say how much value the project creates."),
            op("Os dois", "Both", False, "Só há um ponto: são excludentes.", "There's only one spot: they're exclusive.")]},
        "pistas": [P("Qual medida está em reais e qual em %?", "Which measure is in reais and which in %?"),
                   P("Se só dá para fazer um, qual cria mais valor à taxa exigida?", "If only one can be done, which creates more value at the required rate?"),
                   P("Exemplo resolvido: B cria R$ 80 mil; A, R$ 50 mil. Escolha B, e diga ao comitê que a TIR de A é maior porque o projeto é menor.", "Worked example: B creates R$ 80k; A, R$ 50k. Choose B, and tell the committee A's IRR is higher because the project is smaller.")],
        "regra": P("Entre projetos excludentes, vale o maior VPL. A TIR ajuda a ver a folga, mas não decide sozinha.", "Between exclusive projects, the highest NPV wins. IRR helps show the slack but doesn't decide on its own."),
    },
    "revisao": [{"quem": "fox", "pergunta": P("O payback descontado de um projeto é sempre…", "A project's discounted payback is always…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Maior ou igual ao simples", "Greater than or equal to the simple one", True, "Isso: os fluxos descontados são menores.", "Right: discounted flows are smaller."),
                     op("Menor que o simples", "Smaller than the simple one", False, "Descontar diminui os fluxos: demora mais.", "Discounting shrinks flows: it takes longer.")]}}],
    "diario": P("VPL diz o valor criado; TIR, a taxa que zera o VPL; payback, em quanto tempo o dinheiro volta (o descontado é sempre mais longo). Entre projetos excludentes, vale o maior VPL. TIR colada na taxa exigida = pouca margem para erro.",
                "NPV says the value created; IRR, the rate that zeroes NPV; payback, how long until the money returns (discounted is always longer). Between exclusive projects, the highest NPV wins. IRR close to the required rate = little margin for error."),
}

# ---------------------------------------------------------------------------------------------------
PICO = 300000 + 20000 * 3
assert PICO == 360000
assert 0 <= 350000 + 12000 - PICO <= 5000
PICO_T = 300000 + 25000 * 4
assert PICO_T == 400000

restricao = {
    "id": "o-vale-do-caixa", "mundo": "13", "quem": "vera",
    "titulo": P("O vale do caixa", "The cash valley"),
    "seo": {"slug": "vpl-com-restricao-de-caixa",
            "titulo": P("Projetos com caixa limitado", "Choosing projects with limited cash"),
            "descricao": P("Aprenda a escolher projetos com orçamento limitado, usar o índice de lucratividade com cuidado e medir o pico de necessidade de caixa de uma expansão.",
                           "Learn to choose projects on a limited budget, use the profitability index with care and measure an expansion's peak cash need.")},
    "abertura": P("A Vera desenha no quadro do Canteiro uma linha que desce, chega ao fundo e só depois sobe: “Todo projeto bom passa por este vale. O VPL diz se vale a pena chegar do outro lado. O caixa diz se você sobrevive à descida”.",
                  "Vera draws on the Yard's board a line that falls, hits bottom and only then rises: “Every good project goes through this valley. NPV says whether it's worth reaching the other side. Cash says whether you survive the descent”."),
    "licao": {
        "ideia": [P("Na vida real, o caixa é limitado. Quando não dá para fazer todos os projetos com VPL positivo, o **índice de lucratividade** (VPL ÷ investimento) ajuda a ordenar, mas a melhor **combinação** que cabe no orçamento é o que decide.",
                    "In real life, cash is limited. When not every positive-NPV project can be done, the **profitability index** (NPV ÷ investment) helps rank them, but the best **combination** that fits the budget is what decides."),
                  P("E um projeto não pede só o investimento inicial: no começo, a operação ainda dá prejuízo. O **pico de necessidade de caixa** é o fundo do vale, o pior saldo acumulado. É ele que precisa estar financiado.",
                    "And a project doesn't only need the initial investment: at first, operations still lose money. The **peak cash need** is the bottom of the valley, the worst cumulative balance. That's what must be funded.")],
        "termos": [
            termo("Índice de lucratividade", "Profitability index", "VPL ÷ investimento: quanto valor cada real investido cria.", "NPV ÷ investment: how much value each real invested creates.",
                  "Quantos pontos de nota cada hora de estudo rende.", "How many grade points each hour of study yields.",
                  "VPL de 30 mil num projeto de 120 mil: 0,25.", "NPV 30k on a 120k project: 0.25."),
            termo("Pico de necessidade de caixa", "Peak cash need", "O pior saldo acumulado do projeto antes de começar a se pagar.", "The project's worst cumulative balance before it starts paying for itself.",
                  "O mês mais apertado da reforma da casa, antes de alugar o quarto novo.", "The tightest month of the house refit, before renting out the new room.",
                  "300 mil de obra + 3 meses de 20 mil de prejuízo = 360 mil.", "300k of build-out + 3 months of 20k losses = 360k."),
            termo("Rampa (ramp-up)", "Ramp-up", "Meses iniciais em que a operação ainda não chegou ao volume normal.", "The first months in which operations haven't reached normal volume yet.",
                  "As primeiras semanas de um restaurante novo, ainda sem clientes fiéis.", "A new restaurant's first weeks, still without regulars."),
        ],
        "exemplo": {
            "contexto": P("Uma loja nova custa **R$ 100 mil**. Nos primeiros **2 meses**, perde **R$ 15 mil por mês**; depois, ganha **R$ 10 mil por mês**.", "A new shop costs **R$ 100k**. In the first **2 months** it loses **R$ 15k a month**; then it earns **R$ 10k a month**."),
            "passos": [P("Mês 0: −100. Mês 1: −115. Mês 2: **−130** (fundo do vale).", "Month 0: −100. Month 1: −115. Month 2: **−130** (bottom of the valley)."),
                       P("Mês 3: −120. A partir daí, o saldo sobe 10 por mês.", "Month 3: −120. From then on, the balance rises 10 a month."),
                       P("O financiamento precisa cobrir **R$ 130 mil**, não só os 100 mil da obra.", "Funding has to cover **R$ 130k**, not just the 100k of build-out.")],
            "conclusao": P("Projetos bons quebram por falta de caixa no vale, não por VPL negativo.", "Good projects break for lack of cash in the valley, not for negative NPV."),
        },
        "confira": {
            "pergunta": P("VPL de R$ 20 mil num investimento de R$ 100 mil. O índice de lucratividade é…", "NPV R$ 20k on a R$ 100k investment. The profitability index is…"),
            "opcoes": [op("0,2", "0.2", True, "Isso: 20 ÷ 100.", "Right: 20 ÷ 100."),
                       op("5", "5", False, "Inverteu: VPL ÷ investimento.", "Flipped: NPV ÷ investment."),
                       op("1,2", "1.2", False, "Essa é outra versão (valor presente ÷ investimento). Aqui usamos VPL ÷ investimento.", "That's another version (present value ÷ investment). Here we use NPV ÷ investment.")],
        },
    },
    "etapas": [
        {
            "quem": "vera",
            "pergunta": [P("Um quiosque tem **VPL de R$ 30 mil** e investimento de **R$ 120 mil**. Qual o **índice de lucratividade**?", "A kiosk has **NPV R$ 30k** and a **R$ 120k** investment. What is the **profitability index**?")],
            "resposta": num(0.25, 0.005, [(4, 0.01, "Inverteu: VPL ÷ investimento.", "Flipped: NPV ÷ investment.")], casas=2),
            "pistas": [P("Quanto valor cada real investido cria?", "How much value does each real invested create?"),
                       P("30 ÷ 120.", "30 ÷ 120."),
                       P("Exemplo resolvido: 30.000 ÷ 120.000 = 0,25.", "Worked example: 30,000 ÷ 120,000 = 0.25.")],
            "regra": P("Índice de lucratividade = VPL ÷ investimento. Útil para comparar projetos de tamanhos diferentes.", "Profitability index = NPV ÷ investment. Useful for comparing projects of different sizes."),
        },
        {
            "quem": "tino",
            "pergunta": [P("O instituto tem **R$ 500 mil** para investir. Ordenei pelo índice e peguei os melhores: B e C. Fechado?", "The institute has **R$ 500k** to invest. I ranked by index and took the best: B and C. Done?")],
            "dados": {"legenda": P("Projetos candidatos · valores em R$ mil", "Candidate projects · amounts in R$ thousand"),
                      "colunas": [P("projeto", "project"), P("investimento", "investment"), P("VPL", "NPV"), P("índice", "index")],
                      "linhas": [["A", 300, 60, 0.2], ["B", 200, 50, 0.25], ["C", 250, 55, 0.22], ["D", 150, 30, 0.2]]},
            "previsao": {"pergunta": P("B + C usam 450 mil e criam 105 mil de VPL. Existe combinação melhor que caiba em 500 mil?", "B + C use 450k and create 105k NPV. Is there a better combination that fits in 500k?"),
                         "opcoes": [P("Não, o índice já resolveu", "No, the index already solved it"), P("Sim", "Yes")], "certa": 1,
                         "explica": P("A + B usam exatamente 500 mil e criam 110 mil. O índice ordena, mas sobra caixa parado na escolha do Tino.", "A + B use exactly 500k and create 110k. The index ranks, but Tino's choice leaves cash idle.")},
            "resposta": {"tipo": "escolha", "pergunta": P("Qual combinação o comitê deve aprovar?", "Which combination should the committee approve?"), "opcoes": [
                op("A + B: 500 mil e VPL de 110 mil", "A + B: 500k and 110k NPV", True, "Isso: usa todo o orçamento e cria mais valor.", "Right: it uses the whole budget and creates more value."),
                op("B + C: 450 mil e VPL de 105 mil", "B + C: 450k and 105k NPV", False, "Segue o índice, mas deixa 50 mil parados e cria menos valor.", "It follows the index, but leaves 50k idle and creates less value."),
                op("A + C: 550 mil e VPL de 115 mil", "A + C: 550k and 115k NPV", False, "Não cabe: passa do orçamento de 500 mil.", "It doesn't fit: it exceeds the 500k budget."),
                op("B + C + D: 600 mil", "B + C + D: 600k", False, "Passa do orçamento.", "Over budget.")]},
            "pistas": [P("Liste as duplas que cabem em 500 mil e some os VPLs.", "List the pairs that fit in 500k and add their NPVs."),
                       P("A + B = 500; B + C = 450; A + D = 450; C + D = 400; B + D = 350.", "A + B = 500; B + C = 450; A + D = 450; C + D = 400; B + D = 350."),
                       P("Exemplo resolvido: VPLs 110, 105, 90, 85 e 80. A + B ganha.", "Worked example: NPVs 110, 105, 90, 85 and 80. A + B wins.")],
            "regra": P("Com caixa limitado, maximize o VPL total da combinação que cabe. O índice de lucratividade é um atalho, não a resposta.", "With limited cash, maximise the total NPV of the combination that fits. The profitability index is a shortcut, not the answer."),
        },
        {
            "quem": "fox",
            "pergunta": [P("A expansão aprovada custa **R$ 300 mil** e passa **3 meses** perdendo **R$ 20 mil por mês** antes de engrenar. O instituto separou **R$ 350 mil**. Basta?", "The approved expansion costs **R$ 300k** and spends **3 months** losing **R$ 20k a month** before taking off. The institute set aside **R$ 350k**. Is that enough?")],
            "previsao": {"pergunta": P("O pico de necessidade de caixa é…", "The peak cash need is…"),
                         "opcoes": [P("R$ 300 mil, a obra", "R$ 300k, the build-out"), P("R$ 360 mil", "R$ 360k"), P("R$ 350 mil", "R$ 350k")], "certa": 1,
                         "explica": P("Obra de 300 mil + 3 meses de 20 mil de prejuízo = 360 mil no fundo do vale. Faltam 10 mil.", "300k build-out + 3 months of 20k losses = 360k at the valley bottom. 10k short.")},
            "bancada": {"tipo": "planilha", "titulo": P("Vale do caixa da expansão", "The expansion's cash valley"),
                        "instrucao": P("Ajuste **só o aporte extra** até a folga no fundo do vale ficar entre R$ 0 e R$ 5 mil.", "Adjust **only the extra funding** until the headroom at the valley bottom is between R$ 0 and R$ 5k."),
                        "celulas": [cel("B2", "Investimento na obra", "Build-out investment", 300000), cel("B3", "Prejuízo mensal na rampa", "Monthly loss during ramp-up", 20000),
                                    cel("B4", "Meses de rampa", "Ramp-up months", 3, fmt="int"),
                                    cel("B5", "Pico de necessidade de caixa", "Peak cash need", formula="=B2+B3*B4"),
                                    cel("B6", "Caixa separado", "Cash set aside", 350000), cel("B7", "Aporte extra", "Extra funding", 0),
                                    cel("B8", "Folga no fundo do vale", "Headroom at the valley bottom", formula="=B6+B7-B5")],
                        "editaveis": ["B7"], "saida": "B8",
                        "meta": {"tipo": "alvo", "celula": "B8", "min": 0, "max": 5000}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Com R$ 10 a 15 mil a mais, a folga existe, mas é pequena. O que mais você mostraria ao comitê?", "With R$ 10 to 15k more, there's headroom, but it's small. What else would you show the committee?"), "opcoes": [
                op("Quanto o pico cresce se a rampa durar mais um ou dois meses", "How much the peak grows if ramp-up lasts one or two months longer", True,
                   "Isso. A rampa é a premissa mais incerta; cada mês a mais custa 20 mil de caixa.", "Right. Ramp-up is the most uncertain assumption; each extra month costs 20k of cash."),
                op("Nada: o VPL é positivo", "Nothing: NPV is positive", False, "VPL positivo não paga as contas do mês 3.", "A positive NPV doesn't pay month 3's bills."),
                op("Que o pico é só a obra: depois da inauguração o caixa nunca volta a cair", "That the peak is just the build-out: after opening day, cash never falls again", False, "O prejuízo da rampa também sai do caixa.", "The ramp-up losses also come out of cash.")]},
            "pistas": [P("Pico = obra + prejuízo mensal × meses de rampa.", "Peak = build-out + monthly loss × ramp-up months."),
                       P("360 mil de pico contra 350 mil separados.", "360k peak against 350k set aside."),
                       P("Exemplo resolvido: aporte de 12.000 → folga = 350.000 + 12.000 − 360.000 = 2.000. Digite 12000.", "Worked example: 12,000 extra → headroom = 350,000 + 12,000 − 360,000 = 2,000. Type 12000.")],
            "regra": P("O financiamento cobre o pico de necessidade de caixa, não só o investimento. Teste o pico com uma rampa mais longa.", "Funding covers the peak cash need, not just the investment. Test the peak with a longer ramp-up."),
        },
    ],
    "transferencia": {
        "quem": "comite",
        "pergunta": [P("Caso do comitê: uma cozinha central custa **R$ 300 mil** e deve perder **R$ 25 mil por mês** durante **4 meses** de rampa. Qual o **pico de necessidade de caixa**?", "Committee case: a central kitchen costs **R$ 300k** and should lose **R$ 25k a month** for **4 months** of ramp-up. What is the **peak cash need**?")],
        "resposta": num(PICO_T, 0.5, [(300000, 0.5, "Faltou o prejuízo da rampa.", "The ramp-up losses are missing."),
                                      (325000, 0.5, "A rampa dura 4 meses, não 1.", "Ramp-up lasts 4 months, not 1.")], casas=0, unidade=("R$", "R$")),
        "pistas": [P("Obra + prejuízo de cada mês de rampa.", "Build-out + each ramp-up month's loss."),
                   P("300 + 25 × 4.", "300 + 25 × 4."),
                   P("Exemplo resolvido: 300.000 + 100.000 = R$ 400.000.", "Worked example: 300,000 + 100,000 = R$ 400,000.")],
        "regra": P("Pico de caixa = investimento + perdas acumuladas até a operação se pagar.", "Peak cash = investment + accumulated losses until operations pay for themselves."),
    },
    "revisao": [{"quem": "vera", "pergunta": P("Com orçamento limitado, o critério final para escolher projetos é…", "With a limited budget, the final criterion for choosing projects is…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("O maior VPL total da combinação que cabe", "The highest total NPV of the combination that fits", True, "Isso: o índice só ajuda a ordenar.", "Right: the index only helps rank."),
                     op("Sempre os maiores índices primeiro, até acabar o orçamento", "Always the highest indices first, until the budget is used up", False, "Pode deixar caixa parado e criar menos valor.", "It can leave cash idle and create less value.")]}}],
    "diario": P("Índice de lucratividade = VPL ÷ investimento: ordena, mas a decisão é o maior VPL total que cabe no orçamento. Pico de necessidade de caixa = investimento + perdas da rampa; é ele que precisa de financiamento, com teste de rampa mais longa.",
                "Profitability index = NPV ÷ investment: it ranks, but the decision is the highest total NPV that fits the budget. Peak cash need = investment + ramp-up losses; that's what needs funding, tested with a longer ramp-up."),
}

MUNDOS = [
    {"numero": "11", "nome": "Three Statements", "tema": P("Integração de DRE, balanço e DFC", "Linking the income statement, balance sheet and cash flow"),
     "resumo": P("Ligar as três demonstrações, fechar o balanço e explicar o caixa em operação, investimento e financiamento.", "Link the three statements, balance the balance sheet and explain cash as operating, investing and financing."),
     "missoes": ["as-tres-demonstracoes-ligadas", "o-caixa-explicado"]},
    {"numero": "12", "nome": "Planning", "tema": P("Orçamento, forecast, rolling forecast e variações", "Budget, forecast, rolling forecast and variances"),
     "resumo": P("Comparar orçado e realizado, decompor variações e atualizar projeções sem apagar o plano.", "Compare budget and actuals, break down variances and update projections without erasing the plan."),
     "missoes": ["orcado-contra-realizado", "o-forecast-que-rola"]},
    {"numero": "13", "nome": "Project Finance", "tema": P("VPL, TIR, payback e restrições de caixa", "NPV, IRR, payback and cash constraints"),
     "resumo": P("Avaliar projetos com VPL, TIR e payback, escolher com caixa limitado e financiar o vale do caixa.", "Appraise projects with NPV, IRR and payback, choose with limited cash and fund the cash valley."),
     "missoes": ["vpl-tir-e-payback", "o-vale-do-caixa"]},
]
MISSOES = [ligadas, dfc, orcado, forecast, payback, restricao]
