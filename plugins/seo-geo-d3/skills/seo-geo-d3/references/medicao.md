# Medição

## Antes de mexer

Grave com data, no modelo [registro-inicial.md](../assets/registro-inicial.md):

- Search Console: cliques, impressões, CTR e posição dos últimos 28 dias, mais a exportação completa.
- Páginas indexadas e não indexadas, com os motivos.
- Resultado de `verificar_site.py --salvar`.
- Teste nas IAs.
- Pedidos, contatos ou vendas por canal, se existir.

Anote também cada mudança com o dia. Sem isso ninguém sabe o que causou o quê.

## Onde olhar

| Pergunta | Onde |
| --- | --- |
| Apareço no Google? | Search Console, Desempenho |
| Apareço nas respostas de IA do Google? | Search Console, relatório de IA generativa |
| Sou citado no Copilot e no Bing? | Bing Webmaster Tools, desempenho de IA |
| Recebo visita de IA? | Origem do acesso (chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com) |
| Essa visita compra? | Seu sistema de pedidos, por canal |

**O Analytics não vê tudo.** Quem recusa cookies ou vem de aplicativo some ou vira "direto". **Medido** num dos projetos: o painel próprio, no servidor, contou bem mais visitas de IA que o Google Analytics. Se puder, grave a origem junto com o pedido. Se você tirar a medição de algumas páginas por privacidade, anote o tamanho do que deixou de ver. Quando duas ferramentas discordarem, mostre as duas e não escolha a maior.

## Como não se enganar

- Compare períodos iguais, com os mesmos dias da semana. Os últimos dois ou três dias do Search Console ainda mudam.
- **Época do ano.** Em negócio sazonal, compare com o ano anterior ou com uma página que você não mexeu.
- **Marca separada.** Quem pesquisa o seu nome já conhece você.
- **Amostra pequena.** Com poucas dezenas de cliques ou vendas, mostre os números brutos, não só a porcentagem.
- **Posição média engana.** Aparecer em mais buscas pode piorar a média enquanto os cliques crescem.
- **Venda de IA não prova que a IA convenceu.** Parte já conhecia a marca.
- Primeiro veja se indexou, depois impressões, depois cliques, depois venda. Cada etapa demora mais que a anterior.

## Rotina

- **Toda semana, 15 minutos:** páginas que subiram ou caíram, consultas novas, erros de indexação.
- **Todo mês:** teste nas IAs, uma página melhorada, uma página nova só se houver motivo.
- **A cada mudança grande no site:** rodar a verificação antes e depois.
