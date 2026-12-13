# Acessibilidade do Fox.fin

Auditoria feita em 13/12/2026, no mesmo formato da do Silk.web. Meta: WCAG 2.2 nível AA em todas as telas do jogo, da ementa e das aulas.

## Como foi feita

O script `testes/acessibilidade.mjs` abre o site no Chromium (Playwright) e passa o [axe-core](https://github.com/dequelabs/axe-core) com as regras WCAG 2.0, 2.1 e 2.2 (A e AA) e as boas práticas. Além do axe, ele confere em cada tela:

- se a página rola para o lado (não pode);
- se algum alvo de toque fica menor que 24 × 24 px (WCAG 2.5.8), fora links dentro de texto corrido;
- se o foco do teclado aparece (contorno ou sombra de pelo menos 2 px) ao andar com Tab;
- se, com "reduzir movimento" ligado, a Fox e a trilha ficam paradas.

Ele roda em três tamanhos: computador (1280 × 900), celular (iPhone 13) e uma tela de 320 px de largura (WCAG 1.4.10, refluxo).

## Telas auditadas

- Início na primeira visita e com progresso (os 20 mundos, com os futuros travados).
- Lição em tela focada: ideia, palavra nova, exemplo resolvido, conferência com erro e certa.
- Missão: previsão com grau de certeza, planilha interativa (entradas editáveis, fórmulas e checagens), gráfico de juros, linha do tempo do VPL, comparação de taxas, retorno de erro e acerto com o botão fixo.
- Diagnóstico "Já sei um pouco": pergunta, retorno e resultado.
- Caderno do analista, revisão espaçada, certificado e a janela de ajustes.
- Início em inglês.
- Ementa (`/ementa/`), duas aulas (`/aulas/...`) e a página 404.

## Decisões de acessibilidade próprias do Fox.fin

- **Planilha que um leitor de tela entende.** É uma tabela de verdade (`<table>`, cabeçalhos de linha e coluna). Cada entrada tem nome com a célula e o rótulo ("B3 · Clientes por dia"), cada célula calculada é um botão que mostra a fórmula na barra `fx`, e a seleção é anunciada ("B7: =B2*B3*B4"). O botão "Mostrar fórmulas" abre uma coluna com todas as fórmulas de uma vez.
- **Checagens não dependem de cor.** Cada checagem diz "✓ fecha" ou "✕ não fecha" em texto, além da cor.
- **Números nos dois formatos.** Em português aceita "1.234,56" e "1234,56"; em inglês, "1,234.56". O valor digitado é lido pela própria planilha, sem `eval`.
- **Gráficos com alternativa.** Juros, linha do tempo e taxas têm título, painel com os números principais em texto e legenda que não depende de cor (barra cheia × barra com contorno, traço contínuo × tracejado).
- **Controles deslizantes com valor falado** (`aria-valuetext` com a unidade, como "12,5%").

## O que a auditoria achou e como ficou

| Problema | Onde | Critério | Correção |
|---|---|---|---|
| Botões de célula (B2, B3...) com menos de 24 px de largura | planilha no celular e em 320 px | 2.5.8 | coluna da célula com mínimo de 40 px e botão com mínimo de 32 px |
| Tabela Brasil × EUA rolando sem foco de teclado | ementa | 2.1.1 | região rolável com nome próprio e `tabindex="0"` |
| Duas regiões com o mesmo nome | ementa | boas práticas | a região da tabela ganhou nome diferente do da seção |

Herdado do Finch.stat, que usa a mesma base: resumos de "Como funciona" com 32 px, tabela de calibração com cabeçalho, tabelas largas rolando dentro de uma região, botão EN/PT com nome que começa pelo texto visível e "< Code Fauna" com 24 px.

Resultado: **0 problemas** nas três larguras.

## Conferido à mão

- Tudo funciona só com teclado: Tab para andar, Enter ou Espaço para escolher, digitar nas células, setas nos controles deslizantes.
- Mensagens de acerto, erro, meta cumprida e mudança de tela são anunciadas numa região `aria-live`.
- O idioma da página muda junto com o texto (`lang`), e nomes em inglês dentro do texto em português têm `lang="en"`.
- A opção "Reduzir movimento" nos ajustes funciona mesmo sem a preferência do sistema, e os sons podem ser desligados.

## Auditoria de UI/UX (13/12/2026)

Além das regras WCAG, o jogo foi revisado como app no celular (iPhone 13 e 320 px), no modelo do Coral.py e do Silk.web. Achados e correções:

| Achado | Correção |
|---|---|
| Topo ocupava três linhas no celular | Topo numa linha; a navegação (Início, Caderno do analista, Revisão) virou barra fixa embaixo, com alvos de 44 px e respeito à área segura |
| "Começar a jornada" ficava abaixo da dobra | No celular, o cartão da jornada vem antes do mapa ilustrado |
| Depois de prever ou responder, a bancada e o retorno apareciam fora da tela | A tela rola até a bancada e até o retorno (sem animação quando "reduzir movimento" está ligado) |
| Coluna de fórmulas da planilha cortada no celular | Colunas fixas e quebra das fórmulas quando estão visíveis |
| Comemoração com folhas (herança de outro jogo) | Moedas e notas, no tema de finanças |

Conferido também: botão fixo embaixo na lição e na missão, barra de progresso no topo da tela focada, Fox reagindo a acerto e erro, sons desligáveis em Ajustes, estados de botão travado ("Resolva a etapa para continuar") e foco visível.

## O que ainda falta

- Teste com leitor de tela de verdade (NVDA, VoiceOver no iPhone e TalkBack), principalmente na planilha.
- Teste com pessoas, incluindo quem usa ampliação de tela ou só teclado.

## Como rodar

```sh
npm i --no-save playwright axe-core@4
python3 -m http.server 8000
node testes/acessibilidade.mjs http://localhost:8000/
```

O CI roda essa auditoria em todo PR, e o PR só entra com zero problemas.
