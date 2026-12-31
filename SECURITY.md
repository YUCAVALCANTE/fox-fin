# Segurança

Encontrou uma falha? Não abra uma issue pública. Use **Security → Report a vulnerability** neste repositório no GitHub (aviso privado).

## O que o jogo faz para se proteger

- **Conta a partir da segunda missão.** Dá para jogar tudo sem conta; o progresso fica no navegador (localStorage, chave `fox-fin:v1`). Quem entra com Google ou GitHub tem o progresso guardado no Supabase da Code Fauna, na tabela `progresso_fin`, protegida por RLS: cada pessoa só lê e grava a própria linha.
- **Certificado conferido no servidor.** O certificado só é emitido pela função `emitir_certificado`, que confere no banco se as 8 missões foram concluídas.
- **Sem cookies de rastreamento e sem anúncios.** Métricas de uso são anônimas, opcionais e nunca enviadas em `localhost`.
- **Content Security Policy** em todas as páginas: nenhum script ou estilo inline, nenhum `eval` (a planilha tem um leitor de fórmulas próprio), conexões só com o próprio site e com o Supabase.
- **Fontes locais**, sem chamadas a serviços de terceiros.
- **CI só de leitura** (`permissions: contents: read`), com a action de checkout fixada por hash e sem credenciais persistidas.
- **Branch main protegida** por ruleset (`docs/github/ruleset-fox-fin.json`): PR obrigatório, check `conteudo` verde, sem force push e sem exclusão.
