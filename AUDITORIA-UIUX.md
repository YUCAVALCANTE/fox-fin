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
