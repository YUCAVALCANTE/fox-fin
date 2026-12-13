# Como contribuir

1. Abra uma issue contando o que quer mudar (erro de conta, tradução, acessibilidade, ideia de missão).
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`.
3. O conteúdo é gerado, não editado à mão:
   - missões: `ferramentas/gerar_missoes.py` → `conteudo/` (rode `python3 ferramentas/gerar_missoes.py`; os números de cada missão são conferidos por `assert` no próprio script);
   - ementa: `ferramentas/conteudo.py` → `ementa/index.html` (`python3 ferramentas/gerar_pagina.py`);
   - aulas abertas: `python3 ferramentas/gerar_aulas.py` → `aulas/<slug>/`.
4. Sirva a pasta (`python3 -m http.server 8765`) e rode `node testes/e2e.js`, `node testes/jogo.mjs` e `node testes/acessibilidade.mjs`. O check `conteudo` do CI precisa passar.

Regras de conteúdo: todo texto em português e inglês; conta certa acima de efeito visual (toda resposta numérica tem a conta conferida no gerador); casos, empresas e taxas sempre fictícios e datados, nunca recomendação de investimento; idioma separado de jurisdição (um caso brasileiro pode ser estudado em inglês e vice-versa); todo gráfico com título, unidades e alternativa em texto; cor nunca como único sinal; linguagem simples, para quem só sabe porcentagem. O currículo segue o GDD do Fox.fin no hub da Code Fauna: mudanças de currículo começam lá.

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
