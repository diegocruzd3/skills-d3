# Passo a passo

Para quando a pessoa vai fazer sozinha, e também como roteiro quando você faz por ela.

**Como entregar um passo a passo**

- Só o da tarefa de agora, já com o domínio, os textos e os arquivos **dela** preenchidos. Nada de "coloque aqui a sua descrição" se você pode escrever a descrição.
- Um clique ou uma ação por linha. Diga o que ela deve ver depois e o que fazer se não vir.
- Menus mudam. Os nomes abaixo foram conferidos nas páginas oficiais, lidas em dezembro de 2026, às vezes em cópia de dias antes. Se a tela estiver diferente, peça um print e siga por ele. **Não invente nome de botão.** Em ferramenta que não está aqui, ache a ajuda oficial antes de escrever.
- Termine com "como saber que deu certo".

**Tarefa que não está aqui,** como canonical, preço ou botão de contato: monte o roteiro do mesmo jeito, a partir de [tecnico.md](tecnico.md) e da ajuda oficial da ferramenta.

**O que é sempre da pessoa:** entrar na conta, digitar senha e código, aceitar termos, pagar. Pare nesses pontos e continue depois.

## 1. Search Console

O painel gratuito do Google que mostra em que buscas o site aparece.

1. Abra https://search.google.com/search-console/welcome com a conta Google da empresa.
2. Escolha **Propriedade do site**, se a tela perguntar, e depois:
   - **Domínio**, se ela consegue mexer no DNS (o cadastro técnico do domínio, em geral na empresa onde ele foi comprado). Cobre tudo: com e sem www, http e https. Digite só `dominio.com.br`.
   - **Prefixo do URL**, se não consegue. Digite o endereço completo, com `https://` e a barra final.
3. Prove que o site é dela:
   - **Domínio:** copie o texto que começa com `google-site-verification`. No painel do DNS, crie um registro do tipo **TXT**, com nome vazio ou `@`, e cole o texto no valor. Não apague os registros que já existem.
   - **Prefixo:** escolha **Tag HTML** e cole a etiqueta dentro do `<head>` da página inicial. WordPress, Shopify e Wix têm um lugar próprio para isso, no plugin de SEO, no tema ou nas configurações.
4. Volte e clique em **Verificar**. Pelo DNS pode levar de minutos a dois ou três dias.
5. **Não remova** o registro nem a etiqueta depois: sem eles, o acesso se perde.

**Deu certo quando** o painel abre com o nome do site. Os dados costumam aparecer em alguns dias.

Fontes: https://support.google.com/webmasters/answer/34592 e https://support.google.com/webmasters/answer/9008080

## 2. Sitemap

A lista das páginas que o site quer mostrar aos buscadores.

**Primeiro, veja se já existe:**

| Ferramenta | O que acontece |
| --- | --- |
| WordPress | Cria sozinho em `/wp-sitemap.xml`. Plugin de SEO costuma usar outro endereço, como `/sitemap_index.xml`. Se não existe nenhum, confira em **Configurações > Leitura** a caixa de visibilidade nos mecanismos de busca. Ela precisa estar **desmarcada**: marcada, esconde o site e desliga o sitemap |
| Shopify | Cria sozinho em `/sitemap.xml`. Com a loja protegida por senha, o Google não consegue ler |
| Wix | Cria sozinho em `/sitemap.xml` e envia ao Google quando a lista de SEO do Wix é concluída |
| Outra plataforma | Pesquise na ajuda oficial: nome da ferramenta e "sitemap" |
| Código próprio | Gere no projeto, na publicação, a partir das páginas que existem. Em site pequeno, faça o arquivo à mão |

**Para fazer à mão,** entregue o arquivo pronto, em UTF-8, com os endereços reais do site:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://dominio.com.br/</loc></url>
  <url><loc>https://dominio.com.br/servico</loc></url>
</urlset>
```

Só entra página que abre, pode ser indexada e é o endereço oficial. Coloque o arquivo na raiz do site e acrescente no `robots.txt` a linha `Sitemap: https://dominio.com.br/sitemap.xml`.

**Para enviar:**

1. No Search Console, abra **Indexação > Sitemaps**.
2. Cole o endereço do sitemap e clique em **Enviar**.

**Deu certo quando** a situação mostra **Sucesso** ou **Processado**. Enviar é um aviso, não garante que tudo seja indexado. Se der erro de leitura, abra o endereço do sitemap numa janela anônima.

**Página nova ou muito alterada:** cole o endereço dela na barra do topo (Inspeção de URL), clique em **Testar o URL publicado** e depois em **Solicitar indexação**. Há limite por dia; para muitas páginas, basta o sitemap.

Fontes: https://support.google.com/webmasters/answer/7451001, https://support.google.com/webmasters/answer/9012289, https://help.shopify.com/en/manual/promoting-marketing/seo/find-site-map e https://make.wordpress.org/core/2020/07/22/new-xml-sitemaps-functionality-in-wordpress-5-5/

## 3. Bing Webmaster Tools

Faça depois do Search Console, porque ele aproveita o cadastro.

1. Abra https://www.bing.com/webmasters e entre na conta.
2. Em **Meus sites**, clique em **Importar**.
3. Entre com a conta do Search Console e clique em **Permitir**. Isso dá ao Bing acesso à lista de sites verificados e aos sitemaps.
4. Marque o site e clique em **Importar**.

**Deu certo quando** o site aparece na lista. Os dados podem levar até 48 horas. Quem não quiser ligar as duas contas pode verificar o site por etiqueta ou DNS.

Fonte: https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools (antiga: confira a tela)

## 4. Medição de visitas

Exemplo com o Google Analytics. Outra ferramenta serve, se a pessoa já usa.

1. Em https://analytics.google.com, clique em **Começar a usar** ou, em **Administrador**, em **Criar > Conta**.
2. Crie a propriedade com nome, fuso e moeda.
3. Em **Fluxos de dados**, adicione um fluxo da **Web** com o endereço do site.
4. Copie o código de medição, que começa com `G-`.
5. Cole no campo do Google Analytics da ferramenta do site. Em código próprio, cole o trecho completo logo depois de `<head>`, em todas as páginas.
6. Marque como evento principal o que importa: pedido, contato ou reserva.

**Deu certo quando** o relatório **Tempo real** mostra a sua visita. Pode levar até 30 minutos.

Medição usa dados de quem visita: confira o aviso de privacidade e o consentimento que a lei do país pede. Se a pessoa vende por WhatsApp, comece pelo simples: pergunte "como nos encontrou?" e anote.

Fonte: https://support.google.com/analytics/answer/14183469

## 5. Perfil da Empresa no Google

A ficha que aparece no Google Maps. É gratuita.

1. Pesquise o nome e a cidade no Google Maps. Se a ficha já existe, clique em **Reivindicar esta empresa** e em **Gerenciar agora**.
2. Se não existe, abra https://business.google.com/add e clique em **Inclua sua empresa no Google**.
3. Preencha nome, categoria, endereço ou área atendida, telefone, horário e site, iguais aos do site.
   Se vocês vão até o cliente e ele não vai até vocês, não mostre o endereço: informe só a área de cobertura. Use o nome verdadeiro da empresa, sem palavras de busca acrescentadas.
4. Escolha a forma de verificação que aparecer e siga a tela.
5. Depois de verificada, ponha fotos reais, serviços e a descrição. Escreva você os textos com os fatos do site.

**Deu certo quando** a ficha aparece ao pesquisar o nome e a cidade. Se outra pessoa já controla a ficha, peça o acesso a ela pelo próprio Google.

Fontes: https://support.google.com/business/answer/2911778, https://support.google.com/business/answer/9157481 (área de cobertura) e https://support.google.com/business/answer/3038177 (regras do nome)

## 6. Página de produto ou serviço

1. Liste o que é vendido. Cada item que alguém procuraria separado ganha uma página.
2. Junte os fatos: o que é, para quem, preço ou como é calculado, prazo, o que está incluído, para quem não serve, prova, contato.
3. Escreva pelo modelo [estrutura-de-pagina.md](../assets/estrutura-de-pagina.md). Entregue título, descrição e texto prontos.
4. Ponha o botão de comprar, reservar ou chamar no topo e no fim.
5. Preencha o título e a descrição de busca. Shopify e Wix têm campo próprio na edição da página. No WordPress, isso costuma pedir um plugin de SEO: use o que já existe e nunca dois ao mesmo tempo.
6. Coloque a página no menu ou ligue a partir da inicial.

**Deu certo quando** alguém de fora, no celular, entende a oferta e completa o caminho sem ajuda.

## 7. Página Sobre

Escreva com a pessoa, pela lista de [confianca.md](confianca.md): quem faz, desde quando, onde, como paga, como fala com alguém, o que acontece se der errado. Ligue a página no rodapé.

**Deu certo quando** ela responde "é confiável?" só com fatos que dá para conferir.

## 8. Blog ou guias

Antes, confirme em [o-que-falta.md](o-que-falta.md) se o projeto precisa.

1. Escolha três perguntas reais de clientes, por [conteudo.md](conteudo.md).
2. Crie a seção:
   - **WordPress:** crie uma página chamada Blog e, em **Configurações > Leitura**, escolha-a como página de posts. Ajuda: https://wordpress.org/documentation/article/create-a-static-front-page/
   - **Shopify:** https://help.shopify.com/en/manual/online-store/blogs/adding-a-blog
   - **Wix:** https://support.wix.com/en/article/wix-blog-adding-and-setting-up-your-blog
   - **Código próprio:** uma pasta como `/guias/`, no mesmo domínio, com uma página por pergunta e uma lista de todas.
3. Escreva o primeiro guia inteiro, com um exemplo que só a pessoa tem. Publique depois que ela revisar.
4. Ligue o guia ao produto, e a página do produto ao guia.
5. Confira se ele entrou no sitemap e peça a indexação.
6. Combine um ritmo que ela consiga manter. Um guia bom por mês vale mais que dez vazios.

**Deu certo quando** o guia está indexado e começa a receber impressões nas buscas da pergunta. Isso leva semanas ou mais, e ninguém pode prometer a data.

## 9. llms.txt

Um resumo do projeto em texto. Escreva você, só com fatos que já estão nas páginas:

```markdown
# Nome do projeto

> Uma frase: o que é, para quem e onde atende.

- O que não é ou não faz:
- Preço e prazo, com a data:
- Contato oficial:

## Páginas principais

- [Nome da página](https://dominio.com.br/pagina): o que tem nela
```

Salve como `llms.txt` na raiz do site. Se a ferramenta não deixa enviar arquivo para a raiz, pule: não vale trocar de plataforma por isso. **Deu certo quando** `https://dominio.com.br/llms.txt` abre como texto. Atualize junto com as páginas.

## 10. Aviso de site fora do ar

1. Escolha um monitor de disponibilidade com plano gratuito. Diga que é de terceiro e confira o que o plano oferece hoje.
2. Cadastre a página inicial e uma página que vende.
3. Ligue o aviso para um canal que a pessoa lê todo dia.
4. Na hospedagem e no domínio, confira a renovação e o aviso de cobrança.

**Deu certo quando** o aviso de teste chega.
