> Resposta real da SEO GEO D3, só com um subtítulo e três links de busca revisados, num site **fictício** criado com erros de propósito. Pedido: "Analise o SEO e o GEO do meu site (é a versão local, vai ao ar em breve). É uma pousada em Salinópolis. O que devo fazer primeiro?"

# Diagnóstico de SEO e GEO: Pousada Maré Alta (versão local)

27/12/2026 · Li as 4 páginas que abrem (o mapa do site lista 5 endereços; um não abre) · Sem dados de visitas, reservas ou Google · Não testei se as IAs citam a pousada

SEO é aparecer no Google. GEO é ser citado por IAs, como o ChatGPT.

**O que entendi:** uma pousada em Salinópolis (PA), com café da manhã e suíte família, que quer receber hóspedes. Me corrija se não for isso.

**O que fazer primeiro:** antes de publicar, corrigir uma etiqueta que faz Quartos, Passeios e Sobre dizerem que são a página inicial. Logo depois, colocar um jeito de reservar, que hoje não encontrei em nenhuma página.

## Prioridades

### 1. As páginas internas se apresentam como se fossem a inicial

- **O que vi:** `/quartos`, `/passeios` e `/sobre` têm o "canonical" (a etiqueta que diz qual é o endereço oficial da página) apontando para a inicial.
- **Por que importa:** o Google pode entender que são cópias e deixar de mostrá-las na busca. Como o site ainda não está no ar, o efeito não foi medido.
- **O que fazer:** cada página aponta para ela mesma (passo a passo abaixo).
- **Prova:** Visto no site; Oficial na [documentação do Google sobre canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).

**Junto, uma decisão sua:** o arquivo `robots.txt` (que diz aos robôs o que podem ler) bloqueia o `OAI-SearchBot`, o robô da busca do ChatGPT ([documentação da OpenAI](https://developers.openai.com/api/docs/bots)). Se foi sem querer e você quer aparecer lá, apague estas duas linhas:

```
User-agent: OAI-SearchBot
Disallow: /
```

### 2. Quem quer se hospedar não tem como reservar

- **O que vi:** nas 4 páginas não há telefone, WhatsApp, e-mail, formulário nem botão de reserva. Também não há rua ou bairro, só "Salinópolis, Pará". `/contato` e `/reservas` não existem.
- **Por que importa:** o visitante interessado não tem o próximo passo. Quanto isso custa em reservas, não foi medido.
- **O que fazer:** colocar este bloco no topo e no fim de todas as páginas, com um botão:

> **Reserve pelo WhatsApp: [CONFIRMAR número]**
> [CONFIRMAR rua, número e bairro], Salinópolis, PA
> Diga as datas e quantas pessoas vão. Respondemos [CONFIRMAR horário de atendimento].

- **Como conferir:** peça a alguém de fora para tentar reservar pelo celular.

### 3. Os preços não batem

| Onde | O que diz |
| --- | --- |
| Rodapé de todas as páginas | a partir de R$ 280 |
| Página inicial | a partir de R$ 320, com café |
| Quartos, na tela | suíte família, R$ 450 |
| Quartos, no código lido pelos buscadores | suíte família, R$ 390 |

- **Por que importa:** o hóspede não sabe quanto vai pagar. O efeito em reservas não foi medido.
- **O que fazer:** escolher os valores certos e usar os mesmos na tela e no código. Se o preço muda por temporada, escreva: "Suíte família, até 5 pessoas, com café: R$ [CONFIRMAR] na baixa temporada e R$ [CONFIRMAR] em [CONFIRMAR período]".
- **Prova:** Visto. **Como conferir:** procure "R$" em todas as páginas.

## Passo a passo da primeira

Não sei com que ferramenta o site foi feito. Estes passos valem para código próprio. Troque `SEUDOMINIO.com.br` pelo endereço verdadeiro.

1. Abra o arquivo da página Quartos (ou mande para quem cuida do site).
2. Dentro de `<head>`, troque a linha `rel="canonical"` por:
   `<link rel="canonical" href="https://SEUDOMINIO.com.br/quartos">`
3. Em Passeios, use `https://SEUDOMINIO.com.br/passeios`.
4. Em Sobre, use `https://SEUDOMINIO.com.br/sobre`.
5. Na inicial, use `https://SEUDOMINIO.com.br/`.
6. Se um mesmo modelo gera todas as páginas, corrija no modelo, para que cada uma receba o próprio endereço.
7. Na página de erro, tire essa linha.
8. No `sitemap.xml` (o mapa do site) e no `robots.txt`, troque `http://127.0.0.1:8123` pelo domínio verdadeiro.

**Deu certo quando:** em cada página, ao abrir o código-fonte (Ctrl+U) e procurar "canonical", aparece o endereço daquela própria página.

Se o site for em WordPress, Wix ou parecido, não edite o código: me diga qual é e mande um print da tela de SEO.

## Também antes de publicar (consertos rápidos)

- **Menu "Promoção"** leva a uma página que não existe. Tire o item até haver uma promoção de verdade.
- **Mapa do site** lista `/tarifas-2025`, que não abre. Apague essa linha.
- **Títulos e descrições** (o que aparece no resultado da busca): três páginas têm o mesmo título e nenhuma tem descrição. Pode colar estes:

| Página | Título | Descrição |
| --- | --- | --- |
| Inicial | Pousada em Salinópolis (PA) \| Pousada Maré Alta | Pousada em Salinópolis, no Pará, com café da manhã e suíte família para até 5 pessoas. |
| Quartos | Suíte família em Salinópolis \| Pousada Maré Alta | Suíte para até 5 pessoas, com ar-condicionado e café da manhã. |
| Passeios | Praia do Atalaia e a maré \| Pousada Maré Alta | O Atalaia fica a 10 minutos de carro. Veja o cuidado com a maré antes de estacionar na areia. |
| Sobre | Sobre a Pousada Maré Alta, em Salinópolis | Quem somos, onde ficamos e como falar com a pousada. |

A descrição de Sobre só vale depois que a página tiver esses dados.

- **Texto da inicial:** o mesmo parágrafo aparece duas vezes, se repete nas outras páginas e serviria para qualquer pousada. Sugestão, só com o que o site já diz:

> **Pousada em Salinópolis, com café da manhã**
> A Pousada Maré Alta tem suíte família para até 5 pessoas, com ar-condicionado. A praia do Atalaia fica a 10 minutos de carro. Lá a maré sobe rápido, e um carro estacionado na areia pode ficar preso: por isso avisamos a tábua de maré todo dia no café.

Esse aviso da maré é o que o seu site tem de mais próprio. Vale destacar.

## O que falta no site

| Peça | Situação | Minha proposta |
| --- | --- | --- |
| Fotos | Não há nenhuma | Fotos reais da fachada, dos quartos, do banheiro e do café, cada uma com uma frase que a descreva |
| Página Sobre completa | Só tem o texto genérico | "A Pousada Maré Alta recebe hóspedes em Salinópolis desde [CONFIRMAR ano]. Quem cuida é [CONFIRMAR nome]. Ficamos em [CONFIRMAR endereço]." |
| Informações de hospedagem | Não encontrei | Entrada e saída, pagamento, cancelamento, estacionamento, Wi-Fi, crianças e animais |
| Outros quartos | Só aparece a suíte família | Se houver outros, descrever cada um com capacidade e preço |
| Perfil da Empresa no Google (a ficha no Maps) | Não sei, me diga | Procure o nome no Maps. Se existir, reivindique; se não, crie em [business.google.com/add](https://business.google.com/add), com os mesmos dados do site |
| Search Console (painel do Google sobre buscas) | Não sei | Criar no dia da publicação e enviar o mapa do site |
| Bing Webmaster Tools | Não sei | Importar do Search Console |
| Medição de reservas | Não vi nenhuma no código | Comece perguntando "como nos encontrou?" e anotando |
| Aviso de site fora do ar | Não sei | Um monitor gratuito |
| llms.txt (resumo do site em texto, para IAs) | Não existe | Opcional e sem efeito comprovado. Escrevo depois que os preços forem confirmados |

**Blog: ainda não.** Primeiro as páginas que vendem precisam de contato e preço certo. Depois, se alguém puder manter, há três temas:

1. **Carro na praia do Atalaia: como não ficar preso na maré.** Comece melhorando a página Passeios, com o horário em que vocês avisam, onde estacionar e fotos. Termina em "reserve e receba o aviso da maré no café".
2. **Como chegar de Belém a Salinópolis e à pousada.** Caminho, opções sem carro e ponto de referência. Leva para o contato.
3. **Quando ir: julho, feriados e fora de temporada.** O que muda no movimento e no preço, pela experiência de vocês. Leva para Quartos.

## Quem aparece na busca

Pesquisei com uma ferramenta dos Estados Unidos. **Não é o Google do Brasil nem mostra posição**, e li só títulos e endereços.

- "pousada em Salinópolis perto da praia do Atalaia": sites de reserva, como Hotels.com, Booking e Expedia. Vale conferir se a pousada está neles, com os mesmos dados.
- "o que fazer em Salinópolis... maré... carro na areia": notícias e guias, como [O Liberal](https://www.oliberal.com/para/video-carros-atolam-e-sao-levados-pela-mare-na-praia-do-atalaia-em-salinopolis-1.1149979), [Diário do Pará](https://diariodopara.com.br/cotidiano/misterio-da-mare-conheca-a-praia-do-para-famosa-por-engolir-carros/) e [Viagens e Caminhos](https://www.viagensecaminhos.com/salinopolis-pa/).
- "quando ir... como chegar saindo de Belém": guias de viagem, como [Viagens e Caminhos](https://www.viagensecaminhos.com/salinopolis-pa/) e [O Liberal](https://www.oliberal.com/verao/salinas-veja-como-ir-quanto-custa-onde-ficar-e-o-que-fazer-1.520563).

## O que já está bom

- O texto vem direto no código da página, então os robôs conseguem lê-lo.
- O `robots.txt` permite os robôs do Google e do Bing.
- Página inexistente responde como erro (404), como deve.
- O aviso sobre a maré é informação útil e específica.

## O que não verifiquei

Velocidade, aparência no celular, o site já no domínio real, a presença no Google Maps e nos sites de reserva, e as respostas das IAs. Repita a verificação no dia da publicação. Guardei o resultado de hoje em `seo-geo-antes.json`, para comparar.

## Preciso que você me diga

1. Qual será o domínio e com que ferramenta o site foi feito?
2. Qual o WhatsApp e o endereço completo?
3. Quais são os preços certos, por quarto e por temporada?
4. O bloqueio do robô do ChatGPT foi de propósito?
5. A pousada já tem ficha no Google Maps ou anúncio em sites de reserva?

## Faço ou ensino?

- **Faço para você:** se me passar os arquivos do site, aplico o canonical, o mapa do site, o menu, os títulos, as descrições, os textos e, se você disser sim, o `robots.txt`. Mostro o antes e o depois. Publicar só com o seu "sim".
- **Me ensine:** comece pelo passo a passo acima. Se travar, mande um print.

**Próximo passo:** prioridade 1 e consertos rápidos agora; contato e preços assim que você confirmar os dados. Olhe de novo no dia da publicação e outra vez duas semanas depois, no Search Console. Estamos na virada do ano: se já estiver recebendo pedidos pelas redes, confirme os preços primeiro.
