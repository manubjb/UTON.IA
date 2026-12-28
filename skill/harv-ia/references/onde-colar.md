# Onde colar cada coisa

Dê à pessoa só o trecho da IA que ela está usando agora. Nomes de menus mudam com o tempo: se ela não encontrar, ajude a procurar algo parecido em vez de afirmar com certeza.

## No Claude (claude.ai ou app)

1. **Ficha de Comando** → Configurações, no campo de preferências ou instruções para o Claude. Vale para todas as conversas novas.
2. **Instruções do Projeto** → crie um projeto, por exemplo "QG de {{nome}}", e cole no campo de instruções.
3. **Playbook** (opcional) → no mesmo projeto, adicione aos arquivos.

Se a memória do Claude estiver ligada, ela também ajuda o Harv.IA a lembrar entre conversas, mas a Ficha continua sendo a fonte principal.

**Conta compartilhada?** Se outras pessoas usam a mesma conta, a skill só entra em cena quando alguém chama o Harv.IA pelo nome. Mesmo assim, a Ficha nas preferências vale para todo mundo da conta. Nesse caso, prefira guardar a Ficha só dentro do projeto (nas instruções ou como arquivo).

## Em outras IAs

- **Que aceitam skills (padrão aberto Agent Skills):** a mesma pasta `harv-ia` funciona; cada ferramenta tem sua pasta de skills.
- **ChatGPT:** a Ficha vai nas instruções personalizadas / personalização; Instruções + Playbook podem virar um GPT personalizado ou um projeto (instruções no campo de instruções, Playbook como arquivo).
- **Gemini:** a Ficha vai nas instruções salvas / personalização; Instruções + Playbook podem virar um Gem (instruções + arquivo de conhecimento).
- **Qualquer outra:** se tiver campo de "instruções" ou "memória", a Ficha vai lá; o resto pode ser colado no início de uma conversa.

## Para manter atualizado

Quando a pessoa pedir "atualiza minha ficha", entregue a Ficha nova inteira e lembre: apagar a versão antiga e colar a nova no mesmo lugar.