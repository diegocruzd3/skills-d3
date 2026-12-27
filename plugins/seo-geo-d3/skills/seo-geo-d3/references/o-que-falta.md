# O que falta no projeto

Quem pede ajuda raramente sabe o que está faltando. Não espere a pessoa perguntar: passe por esta lista em todo diagnóstico e diga o que falta, por que importa e como resolver.

**Regras da lista**

- Confira antes de dizer que falta. "Não encontrei" depois de olhar o menu, o rodapé e o sitemap é diferente de "não olhei".
- A falta é **Visto**. O efeito dela só é medido com dados: sem eles, diga "efeito não medido".
- Nem todo projeto precisa de tudo. Quando a peça não serve, diga "não precisa" e o motivo. Isso também é orientação.
- A peça que falta só entra nas prioridades se pesar mais que os problemas achados. As outras vão para "O que falta", na ordem de fazer.

## A lista

| Peça | Quem precisa | Como saber se existe | Como resolver |
| --- | --- | --- | --- |
| **Search Console** | Todo site público | Só a pessoa sabe: pergunte | [Passo 1](passo-a-passo.md#1-search-console) |
| **Sitemap** | Todo site público com mais de uma página | `verificar_site.py` ou `/sitemap.xml` e `/wp-sitemap.xml` | [Passo 2](passo-a-passo.md#2-sitemap) |
| **Bing Webmaster Tools** | Quem quer aparecer também no Bing e no Copilot | Pergunte | [Passo 3](passo-a-passo.md#3-bing-webmaster-tools) |
| **Medição de visitas e de pedidos ou contatos** | Todo projeto que quer saber se deu resultado | Pergunte; no código, procure a etiqueta de medição | [Passo 4](passo-a-passo.md#4-medição-de-visitas) |
| **Perfil da Empresa no Google** | Quem atende o público num endereço ou vai até o cliente. Loja só online não precisa | Pesquise o nome e a cidade, ou pergunte | [Passo 5](passo-a-passo.md#5-perfil-da-empresa-no-google) |
| **Uma página para cada coisa que vende** | Loja, serviço, SaaS, curso | Menu e sitemap: tudo está junto numa página só? | [Passo 6](passo-a-passo.md#6-página-de-produto-ou-serviço) |
| **Contato e jeito de comprar, reservar ou agendar** | Todo projeto que vende ou atende | Tente completar o caminho | [Passo 6](passo-a-passo.md#6-página-de-produto-ou-serviço) |
| **Página Sobre** | Todo projeto em que alguém pergunta "é confiável?" | Menu e rodapé | [Passo 7](passo-a-passo.md#7-página-sobre) |
| **Blog, guias ou central de ajuda** | Veja a regra abaixo | Menu, `/blog`, sitemap | [Passo 8](passo-a-passo.md#8-blog-ou-guias) |
| **llms.txt** | Opcional, mas desejável. Sem efeito comprovado. Não descarte: ofereça escrever, depois das prioridades | `/llms.txt` | [Passo 9](passo-a-passo.md#9-llmstxt) |
| **Aviso de site fora do ar** | Todo site que vende ou atende | Pergunte | [Passo 10](passo-a-passo.md#10-aviso-de-site-fora-do-ar) |

## Precisa de blog?

**Sim, recomende** quando as três respostas forem sim:

1. O cliente faz perguntas antes de comprar, e elas ainda não têm página no site.
2. Ao pesquisar essas perguntas, aparecem artigos, guias ou ferramentas, e não só lojas, mapas ou órgãos públicos.
3. Alguém consegue escrever ou revisar com experiência própria, e manter.

Nesse caso, não diga só "crie um blog". Entregue os três primeiros temas, com a pergunta do cliente, o que cada página precisa ter e para qual produto ela leva. Ofereça escrever a primeira.

**Ainda não** quando a página que vende está fraca, sem preço, sem contato ou sem resposta: arrume essa antes. **Não** quando ninguém vai manter. Uma seção de dúvidas ou dois guias fixos podem resolver melhor que um blog parado.

"Blog" é só o nome da seção. O que ajuda é a página que responde a uma pergunta real. Para SaaS, costuma ser a central de ajuda; para loja, o guia de compra; para serviço, a página que explica o processo.

## Projeto já avançado

Se quase tudo existe, não invente falta. Diga o que está completo e proponha o próximo nível, com o motivo visto no site ou nos dados:

- Melhorar a página que já aparece e recebe pouco clique (Search Console).
- Atualizar o que venceu: ano no título, prazo, preço, temporada.
- Responder a pergunta de cliente que ainda não tem página.
- Fazer o teste nas IAs e corrigir o que elas dizem de errado.
- Buscar presença verdadeira fora do site ([confianca.md](confianca.md)).

Sem os dados, o próximo passo é consegui-los: diga exatamente qual arquivo exportar.
