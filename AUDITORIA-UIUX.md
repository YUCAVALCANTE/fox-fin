# Auditoria de UI/UX do Fox.fin

Feita em 13/12/2026, seguindo o passo 7 do prompt de jogo novo da Code Fauna. Complementa a auditoria automática de acessibilidade (ACESSIBILIDADE.md, axe WCAG 2.2 AA no CI, 0 problemas).

## Como foi feita

- Telas olhadas de verdade em capturas: computador 1280×900, celular 390×844 (iPhone 13) e 320×640, em português e inglês, com e sem "reduzir movimento".
- Script de medição no celular: todo alvo de toque com menos de 44 px e qualquer rolagem lateral.
- Fluxos jogados do começo ao fim: primeira visita, lição do mundo 01, missão com previsão + bancada + retorno, missão 3 (planilha com fórmulas), Caderno do analista, Revisão, troca de idioma.
- Referência de experiência: Coral.py e Silk.web.

## Telas

Início (cena + cartão da jornada + mapa dos 20 mundos), lição em tela focada, missão (previsão, bancada, retorno, cartão do caderno), Caderno do analista, Revisão, ementa, aulas e 404.

## Problemas encontrados e correções

| # | Gravidade | Problema | Correção |
|---|---|---|---|
| 1 | Alta | No celular, "Começar a jornada" ficava abaixo da dobra, depois do mapa ilustrado | O cartão da jornada vem antes do mapa no celular |
| 2 | Alta | Depois de registrar a previsão ou de resolver, a bancada e o retorno apareciam fora da tela, sem o aluno perceber | A tela rola sozinha até a bancada e até o retorno; sem animação com "reduzir movimento" |
| 3 | Média | Topo ocupava três linhas no celular (marca, menu e controles) | Topo numa linha; o menu virou barra fixa embaixo, como num app, com área segura do iPhone |
| 4 | Média | O `backdrop-filter` do topo prendia a barra fixa dentro dele | Desligado no celular |
| 5 | Média | Alvos de toque de 30 a 42 px no celular (voltar, idioma, Entrar, Ajustes, botões do cartão, meta semanal, ✕ da lição) | Todos com 44 px no celular |
| 6 | Média | Coluna "Fórmula" da planilha cortada no celular | Colunas fixas e fórmula quebrando linha quando as fórmulas estão visíveis |
| 7 | Média | Em 320 px o topo passava 46 px da tela e a fala da Fox virava uma coluna estreita | Em telas estreitas a marca sai do topo (o Início está na barra de baixo) e a fala vai para baixo do retrato |
| 8 | Média | O nome "Fox.fin" encostava em "Entrar"; "Sign in" quebrava em duas linhas no inglês | No celular a marca fica só no ícone (nome segue para leitor de tela); botões sem quebra |
| 9 | Baixa | O botão principal se chamava "Continuar" na lição e "Seguir" na missão | "Continuar" em todas as telas |
| 10 | Baixa | "Uns 22 min" soava estranho em caixa alta | "Cerca de 22 min" |
| 11 | Baixa | O link "Pular para o conteúdo" aparecia pela metade no topo em 320 px | Escondido por deslocamento, aparece inteiro só com o foco |
| 12 | Baixa | Comemoração com folhas, herança de outro jogo | Moedas e notas, no tema de finanças |

## Conferido e aprovado

- Sensação de app: tela focada na lição e na missão, barra de progresso no topo, botão principal fixo embaixo, ✕ para sair, nada de cara de ementa dentro do jogo.
- Retorno a cada ação: Fox reage a acerto e erro, mensagem diz o que fazer, previsão comparada com o resultado, sons desligáveis em Ajustes.
- Estados: botão travado ("Resolva a etapa para continuar"), foco visível, hover, desativado.
- Inglês com tamanho parecido com o português, sem estourar.
- Computador: nada mudou de lugar.

## Capturas depois das correções

Em `docs/capturas/uiux/`: início no celular (PT e EN), lição, bancada, acerto, 320 px e computador.

## Ficou para depois

- O início no celular rola bastante por causa do mapa dos 20 mundos. É o mesmo padrão do Coral e do Silk (mapa da jornada inteira), então ficou assim.
- Teste de teclado virtual cobrindo campo de digitação: conferido só no emulador; vale olhar num celular real.

## Redesenho visual (13/12/2026, segunda rodada)

Pedido: a tela inicial parecia genérica ("um quadradão"); o jogo fala de instituto, então tinha que parecer um instituto. Régua: o Silk.web.

| # | Gravidade | Problema | Correção |
|---|---|---|---|
| 13 | Alta | Mapa dos mundos em cartões quadrados, igual a outros jogos, sem cara de lugar | O mapa virou o prédio do Instituto Meridian em corte: 4 andares (atos) de 5 salas (mundos). A sala atual fica acesa com a Fox e a placa "Você está aqui"; as do MVP ainda trancadas ficam com a luz apagada e a porta fechada; as que vêm nas próximas versões ficam com as cortinas fechadas. Clicar numa sala abre a sala na lista |
| 14 | Alta | Lista dos 20 mundos em grade de cartões | Cada ato é um andar (Térreo, 1º, 2º, 3º) e cada mundo uma sala com nome próprio (Sala das Perguntas, Cofre do Tempo, Auditório do Comitê...), porta desenhada e estado (concluída, você está aqui, porta trancada, em breve). A sala atual já vem aberta |
| 15 | Alta | Raposa com traço simples e chapado | Raposa redesenhada: cabeça com tufos nas bochechas, degradê no pelo, olhos com íris e brilho, óculos com reflexo, terno verde do instituto com lapelas, camisa, gravata azul e lenço cobre. Continua piscando, respirando, abanando a cauda, olhando o ponteiro e reagindo |
| 16 | Média | Cena de abertura era a raposa sobre uma barra marrom com dois ícones | Escritório da Fox: janela com a cidade ao amanhecer e a torre do instituto, luz entrando, estante, planta, luminária, planilha e café com vapor. A Fox fica atrás da mesa |
| 17 | Média | Tino, Vera e o Comitê eram só ícones num círculo | Retratos de verdade no mesmo estilo: Tino é uma lebre analista aprendiz (crachá e camisa azul), Vera uma texuga mentora (óculos de meia-lua com cordão e lenço cobre) e o Comitê é presidido por um cervo de terno e gravata-borboleta |

As espécies de Tino, Vera e do presidente do Comitê não estão no GDD (que só define a Fox); foram escolhidas para não repetir mascotes de outros jogos da coleção.

Conferido depois: axe 0 problemas (computador, celular, 320 px), 320 px sem rolagem lateral, alvos de 44 px no celular, animações novas (vapor, folhas, nuvens, janelas, estrelas, bandeira, sala atual) paradas com "reduzir movimento". As cópias estáticas da Fox (ementa, certificado, imagem de compartilhamento) saem da mesma miniatura 3D (`ferramentas/arte/gerar_maquete.py`, imagens em `img/maquete/`).

Capturas em `docs/capturas/redesenho/`.

## O instituto em todas as telas (14/12/2026)

A auditoria visual da coleção deixou o Fox.fin como parcial: a fachada do prédio estava boa, mas a lista das salas era de faixas retangulares, a lição e a missão eram um cartão branco genérico e, no celular, a cena só aparecia depois do texto. Régua usada tela por tela: "parece um lugar ou um formulário?".

| # | Gravidade | Problema | Correção |
|---|---|---|---|
| 18 | Alta | Lista das 20 salas em faixas retangulares | Cada andar é um corredor com 5 portas (luz das arandelas, rodapé de madeira). A porta da sala atual fica acesa; as concluídas ficam verdes; as trancadas, de madeira escura; as próximas versões, tracejadas. A porta abre o painel da sala com as missões (botão com `aria-expanded`) |
| 19 | Alta | Lição e missão num cartão branco sem nada do instituto | A tela focada é uma sala: parede com rodapé, janela com a cidade e estante dos lados (telas largas), placa de latão "Sala 01" no topo, a palavra nova num quadro-verde com moldura de madeira, a missão num dossiê, e o botão sobre o tampo da mesa com a Fox sentada ao lado |
| 20 | Alta | A Fox não aparecia durante a lição e a missão | A Fox fica na mesa em todas as telas focadas e reage a cada acerto e erro, junto com a do retorno |
| 21 | Média | No celular a cena só aparecia depois do texto | O escritório da Fox vem primeiro; o botão "Começar a jornada" sobe para o topo da prancheta, ainda acima da dobra |
| 22 | Média | Painel de progresso genérico | Prancheta com prendedor, nível numa placa de latão e barra de progresso como régua |
| 23 | Média | Caderno e Revisão sem identidade | Faixa ilustrada no topo: Biblioteca do Instituto e Sala de Revisão, com a Fox |

Conferido depois: axe 0 problemas (computador, celular, 320 px), 320 px sem rolagem lateral, alvos de 44 px no celular, animações paradas com "reduzir movimento". Capturas em `docs/capturas/instituto/`.

## Lote C (mundos 16 a 20), dezembro de 2026

Telas novas: a bancada de Monte Carlo (sala 17) e a avaliação do comitê com rubrica (sala 20). Capturas em `docs/capturas/uiux/lote-c-*.png` (computador 1280 px e celular 375 px).

- Monte Carlo: controle deslizante com valor visível, histograma em verde (VPL positivo) e cobre (VPL negativo) com linha tracejada no zero, legenda que não depende só da cor, três números em destaque e a tabela alternativa em "Ver o resumo em tabela". No celular, os rótulos do histograma crescem para continuar legíveis.
- Rubrica: tabela com cabeçalho, pesos e nota final, veredito com ícone e texto (não só cor) e a regra de pontuação logo abaixo. No celular, a caixa ficava 13 px mais larga que a tela; corrigido com largura máxima e espaçamento menor.
- axe (WCAG 2.2 AA) nas duas telas, em computador e celular: 0 problemas. Sem rolagem lateral em 375 px.
