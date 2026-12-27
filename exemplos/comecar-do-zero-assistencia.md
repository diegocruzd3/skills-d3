> Resposta real da SEO GEO D3, sem retoque, a um negócio **fictício**. Pedido: "Tenho uma assistência técnica de máquina de lavar em Belém, só eu e meu irmão. Fiz o site no WordPress, só tem a página inicial e contato. Quase ninguém me acha no Google, acho que nem tenho sitemap, e não sei se preciso de blog. Não entendo nada disso, o que eu faço?"

Para uma assistência técnica de bairro e cidade, eu **não começaria pelo blog**. Começaria pela ficha da empresa no Google Maps, depois conferiria se o Google consegue ler o seu site, e só então melhoraria as páginas.

Ainda não vi o seu site, porque você não mandou o endereço. O que segue se baseia no que você contou e em pesquisas que fiz em 27/12/2026.

## O que fazer, nesta ordem

1. **Criar ou completar o Perfil da Empresa no Google.** É a ficha gratuita que aparece no mapa, com telefone e avaliações. Segundo o Google, o resultado local depende principalmente de três coisas: o quanto a ficha combina com a busca, a distância e o quanto a empresa é conhecida (avaliações contam aqui).
2. **Conferir se o site não está escondido do Google** e ligar o Search Console, o painel gratuito que mostra se e como você aparece.
3. **Arrumar a página inicial**, para dizer com clareza o que vocês consertam, onde atendem e como chamar.

Nada disso garante posição nem prazo.

**Sobre o sitemap** (a lista das páginas do site, para o Google): o WordPress costuma criar sozinho. Você provavelmente não precisa fazer um, só conferir (passo 2).

**Sobre o blog:** ainda não. Primeiro a página que vende. E quando pesquisei "máquina de lavar não centrifuga", apareceram principalmente fabricantes e sites grandes, de fora de Belém. Mais adiante, se você ou seu irmão tiverem tempo de escrever com a experiência de vocês, três bons temas são: "máquina não centrifuga", "máquina não solta a água" e "máquina vazando". Cada texto contando o que vocês mais encontram, o que o cliente pode conferir sozinho com segurança e quando chamar.

## Passo 1: a ficha no Google

1. Abra o Google Maps e procure o nome da empresa junto com "Belém".
2. Se ela já aparecer, toque na opção de reivindicar e depois em **Gerenciar agora**.
3. Se não aparecer, entre em business.google.com/add com a conta Google da empresa e clique em **Inclua sua empresa no Google**.
4. No nome, use só o nome verdadeiro. Não acrescente "conserto de máquina de lavar Belém" se isso não fizer parte do nome: o Google não permite.
5. Se o cliente não vai até vocês (ou a empresa funciona em casa), não mostre o endereço. Informe só a área atendida.
6. Escolha a forma de verificação que o Google oferecer e siga a tela.
7. Para ajustar a área: **Editar perfil > Local > Área de cobertura > Editar**. Cabem até 20 áreas. Marque só onde vocês vão de verdade.
8. Coloque telefone, horário, o endereço do site, os serviços e fotos reais (vocês trabalhando, a bancada, o carro).
9. Cole esta descrição, depois de completar os colchetes e apagar o que não for verdade:

> Conserto de máquina de lavar em Belém. Somos dois irmãos e atendemos [bairros]. Trabalhamos com [marcas e tipos: lavadora, lava e seca, tanquinho]. [Atendimento em casa ou na oficina]. Fale com a gente pelo WhatsApp [número].

**Deu certo quando** a ficha aparece ao procurar o nome e a cidade. Depois disso, peça avaliação a cada cliente atendido. Sem brinde em troca e sem pedir só para quem gostou. Responda todas.

## Passo 2: o site

1. No painel do WordPress, abra **Configurações > Leitura**.
2. Veja a caixa **Impedir que mecanismos de pesquisa indexem este site**. Ela deve estar **desmarcada**. Se estiver marcada, desmarque e salve. Isso sozinho pode explicar o sumiço.
3. No navegador, abra `seusite.com.br/wp-sitemap.xml` (com o seu endereço). Se não abrir, tente `seusite.com.br/sitemap_index.xml`. Aparecendo uma lista de links, o sitemap existe.
4. Entre em https://search.google.com/search-console/welcome e escolha **Domínio**. Digite só `seusite.com.br`.
5. Copie o código que começa com `google-site-verification`.
6. Na empresa onde você comprou o domínio, procure a área de DNS, crie um registro do tipo **TXT** com esse código e não apague os outros. Se travar aqui, me mande um print.
7. Volte e clique em **Verificar**. Pode levar até alguns dias.
8. No Search Console, abra **Indexação > Sitemaps**, cole o endereço que funcionou no item 3 e clique em **Enviar**.

**Deu certo quando** o sitemap aparece como **Sucesso** ou **Processado**. Isso não garante que todas as páginas entrem no Google.

## Passo 3: a página inicial

**Título:** Conserto de máquina de lavar em Belém | [nome da empresa]
**Descrição:** Assistência técnica de máquina de lavar em Belém, feita por dois irmãos. Veja os bairros atendidos e chame no WhatsApp.

**Texto:**

> # Conserto de máquina de lavar em Belém
> Consertamos [tipos e marcas] em [bairros]. Somos dois irmãos e [há quanto tempo]. Chame no WhatsApp: [número].
>
> ## Problemas que resolvemos
> Não centrifuga, não solta a água, vaza, não liga, faz barulho. [Deixe só o que vocês fazem]
>
> ## Como funciona o atendimento
> [Como agenda, se cobra visita ou orçamento e quanto, prazo comum, garantia do serviço]
>
> ## Quem vai até a sua casa
> [Nomes, foto de vocês dois, experiência]

Ponha um botão de WhatsApp no começo e no fim. Se vocês não são autorizados pelo fabricante, não escrevam "autorizada"; digam que são uma assistência independente.

Para mudar o título e a descrição que vão para o Google, o WordPress costuma precisar de um plugin de SEO. Se já houver um, use esse. Não instale dois.

Quando essa página estiver pronta, o próximo passo é uma página para cada serviço que o cliente procura separado (por exemplo, lava e seca, se vocês atendem).

## Outras coisas, para depois

| O quê | Minha sugestão |
| --- | --- |
| Saber de onde vêm os clientes | Comece já: pergunte "como nos achou?" e anote |
| Página "Sobre" | Vale a pena: foto, nomes, desde quando, garantia |
| Bing (o buscador da Microsoft) | Depois do Search Console, importe o site em bing.com/webmasters |
| llms.txt (um resumo do site para IAs) | Pode esperar, não tem efeito comprovado |

## O que vi na busca

Pesquisando conserto de máquina de lavar em Belém, apareceram sites que juntam vários prestadores, como o GetNinjas, listas telefônicas e a Porto Seguro. Minha ferramenta de busca é dos Estados Unidos e não mostra o mapa: **isso não é o que o seu cliente vê, nem a sua posição**.

## O que preciso de você

1. O endereço do site.
2. O nome da empresa, e se ela já aparece no Google Maps.
3. O cliente vai até vocês ou vocês vão até ele?
4. Quais marcas, serviços e bairros atendem?
5. Cobram visita? Qual a garantia?

Com isso, eu olho o que estiver público no site e devolvo os textos prontos, sem colchetes no que você responder. Entrar nas suas contas eu não consigo daqui, então essa parte é com você, e eu acompanho pelos prints.

**Comece hoje** pela caixa do item 2 do passo 2, que é rápida, e depois faça a ficha do passo 1. Volte a olhar em **27/01/2027**: se a ficha foi verificada, quantas avaliações chegaram, quantas pessoas disseram que acharam vocês no Google e o que o Search Console mostra.

### Fontes
- [Google: adicionar ou reivindicar o Perfil da Empresa](https://support.google.com/business/answer/2911778?hl=pt-BR)
- [Google: área de cobertura](https://support.google.com/business/answer/9157481?hl=pt-BR)
- [Google: regras do Perfil da Empresa](https://support.google.com/business/answer/3038177?hl=pt-BR)
- [Google: como funciona a classificação local](https://support.google.com/business/answer/7091?hl=pt)
- [WordPress: sitemap automático](https://make.wordpress.org/core/2020/07/22/new-xml-sitemaps-functionality-in-wordpress-5-5/)
- [GoDaddy: a caixa que esconde o site](https://www.godaddy.com/pt-br/help/allow-search-engines-to-index-my-wordpress-site-27809)
- [Google: verificar o site no Search Console](https://support.google.com/webmasters/answer/9008080)
- [Busca: GetNinjas em Belém](https://www.getninjas.com.br/assistencia-tecnica/lava-roupa/pa/belem), [lista telefônica](https://www.guiatelefone.com/belem-pa/comercio-de-produtos-e-servicos/1164527/disk-maquina), [Porto Seguro](https://www.portoseguro.com.br/servicos/conserto-de-lavadora-de-roupa-ou-tanquinho), [Samsung sobre centrifugação](https://www.samsung.com/pt/support/home-appliances/what-to-do-if-your-washing-machine-is-not-spinning)
