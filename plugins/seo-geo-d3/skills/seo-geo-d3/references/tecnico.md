# Base técnica

Siga nesta ordem. Um problema de cima anula o trabalho de baixo.

## 1. O robô consegue ler?

- **Página inicial e páginas principais respondem 200**, sem login e sem exigir clique.
- **O texto está no HTML que o servidor entrega.** Teste: ver o código-fonte da página (não o inspetor) e procurar uma frase do texto. O Google costuma executar JavaScript; outros robôs podem não executar.
- **robots.txt** não bloqueia a página nem os arquivos de estilo e script que ela usa. Ele controla leitura, não indexação: página bloqueada ainda pode aparecer sem descrição, e um noindex dentro dela não é lido.
- **Firewall.** Proteção contra robôs pode barrar buscadores mesmo com o robots.txt certo. O teste com `--testar-robos` só imita o nome do robô. A confirmação vem da Inspeção de URL do Search Console e dos registros do servidor.
- **Falha temporária.** Se o banco cair, a página deve responder 503 ou manter a última versão boa. Nunca noindex, página vazia com 200 ou 404.
- **Site fora do ar.** Ponha um monitor externo, gratuito serve, que abra a página inicial, uma página interna e o sitemap e avise por mensagem. Ligue também o aviso de cobrança da hospedagem e do domínio. **Observado** num dos projetos: as quedas atrapalharam mais que os defeitos de código, e ninguém foi avisado.

## 2. Pode ser indexada?

- Sem `noindex` na meta robots nem no cabeçalho `X-Robots-Tag`. Confira ambientes de teste que foram ao ar com noindex, e o contrário: ambiente de teste aberto ao Google.
- Sem `nosnippet` ou `max-snippet:0`, se a intenção é aparecer nas respostas de IA do Google. **Oficial:** a página precisa estar indexada e poder mostrar trecho.
- No Search Console, em Configurações, o controle de IA generativa da Busca vem ligado. Veja se alguém desligou.

## 3. O endereço é um só?

- Uma versão do domínio (com ou sem www, sempre https). As outras redirecionam com 301.
- **Canonical** é a etiqueta que diz qual é o endereço oficial. Cada página com conteúdo próprio aponta para ela mesma.
- **Erro que apareceu nos dois projetos de origem: canonical apontando para a home.** O valor vaza do layout geral para páginas internas ou de erro. Confira uma página de cada tipo, também com o JavaScript bloqueado.
- Endereço que não existe responde **404 de verdade**, com noindex e sem canonical para a home.
- **Vai mudar endereços?** Antes, exporte as páginas do Search Console. Todo endereço que já aparece no Google precisa continuar abrindo ou redirecionar com 301 para o equivalente, não para a home. **Medido** num dos projetos: 93,8% das impressões iam para endereços que davam 404. Depois do redirecionamento, o Google levou cerca de três semanas para trocar os antigos. Mantenha os redirecionamentos e espere semanas antes de julgar. Prefira no endereço um código que não muda; nome, cidade e categoria mudam.

## 4. O Google acha a página?

- **Sitemap** só com páginas que respondem 200, podem ser indexadas e são o próprio canonical. `lastmod` só com data real de mudança. O Google ignora `priority` e `changefreq`.
- Toda página importante recebe link de outra página, com texto que diz o destino. Página que só existe no sitemap é fraca.
- Paginação com links reais, não só rolagem infinita.
- Página nova ou muito alterada: peça indexação na Inspeção de URL. Pedir não garante.
- **IndexNow** avisa o Bing e outros buscadores participantes. Não avisa o Google. "Recebido" não é "indexado".

## 5. A página se explica?

- Um título próprio por página, com o assunto no começo. Não há limite oficial; perto de 60 caracteres costuma caber na tela.
- Descrição própria nas páginas que importam. O Google pode trocar por um trecho do texto, então o começo do texto também precisa ser bom. Lacunas como "____" e menus no topo viram trecho ruim.
- Um título principal (H1) claro e subtítulos na ordem.
- `lang` certo, imagens informativas com texto alternativo.

## 6. Dados estruturados

- **Oficial:** não são exigidos para as respostas de IA do Google, e não existe marcação especial para isso.
- Valem a pena quando dão resultado especial: produto, artigo, trilha de navegação, vídeo, evento, vaga, negócio local.
- O resultado visual de perguntas frequentes acabou no Google em maio de 2026. Não venda FAQPage como vantagem. Perguntas na tela continuam úteis para quem lê.
- Tudo o que está marcado precisa estar na tela, igual. Nada de nota ou avaliação inventada.
- Preço, prazo e contato saem de um lugar só para a tela, os dados estruturados e o feed de produtos.

## 7. Celular e velocidade

- Meça as páginas que recebem visita no PageSpeed Insights. Dado de campo vale mais que nota de laboratório.
- Ganhos comuns: imagem principal no tamanho certo e sem carregamento adiado, menos JavaScript antes da primeira tela, fontes com carregamento que não trava o texto, espaço reservado para imagem e anúncio.
- Velocidade boa não compensa página que não responde. Resolva se estiver ruim, não persiga 100.

## Trava para não quebrar de novo

Em projeto com código, ponha na publicação: título e descrição presentes e únicos, canonical certo, 404 verdadeiro, sitemap coerente, pergunta marcada igual à da tela, preço igual em todo lugar. `verificar_site.py --falhar` termina com erro quando há item crítico. Rode também contra o site publicado: há defeito que só aparece no ar.
