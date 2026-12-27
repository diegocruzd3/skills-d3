# SEO GEO D3

**Método D3 · versão 1.0.0**

Uma skill gratuita, em português, para a sua IA analisar e melhorar um site: aparecer no Google (**SEO**) e ser citado por ChatGPT, Gemini, Perplexity e outras IAs (**GEO**).

Serve para qualquer projeto: loja, negócio local, prestador de serviço, SaaS, blog, portal, curso, instituição, ou um site que ainda nem existe. A skill [adapta o caminho ao tipo de projeto](plugins/seo-geo-d3/skills/seo-geo-d3/references/tipos-de-projeto.md).

**De onde vem.** Eu montei este método trabalhando em dois projetos meus em 2026: uma loja sazonal de Natal e um site de eleições com milhares de páginas, que já saiu do ar. Os números citados são deles. Deu certo em algumas coisas e errado em outras, e as duas partes estão em [casos reais](plugins/seo-geo-d3/skills/seo-geo-d3/references/casos-reais.md). Esta é a versão 1: quero melhorá-la com o que acontecer nos projetos de quem usar.

## O Método D3

1. **Diagnóstico:** entender o projeto e achar, com prova, o que corrigir primeiro.
2. **Desenvolvimento:** corrigir, escrever e publicar uma prioridade por vez.
3. **Disciplina:** medir, manter e melhorar com constância.

Duas regras valem sempre: **só dado real** e **no máximo três prioridades por vez**.

## O que você pode pedir

| Peça assim | O que ela faz |
| --- | --- |
| "Analise o SEO do meu site: [endereço]" | Lê o site como um robô e aponta até três prioridades, com a prova de cada uma |
| "O que falta no meu site?" | Passa por sitemap, blog, páginas, medição e outras peças; propõe o que criar e diz o que você não precisa |
| "Me ensine" ou "faça para mim" | Dá o passo a passo com os seus dados, ou faz por você, com a sua permissão, se a sua IA tiver acesso |
| "Corrija o primeiro problema" | Muda o código ou entrega o texto pronto para colar |
| "Que página devo criar?" | Sugere poucas, com o motivo, e diz o que não vale criar |
| "Escreva a página de [serviço]" | Escreve com os seus fatos e marca o que falta confirmar |
| "As IAs me citam?" | Cria as perguntas e a tabela, e lê os resultados com você |
| "Funcionou?" | Compara o site e o Search Console antes e depois |

Veja três exemplos reais de resposta, em projetos fictícios: [um diagnóstico](exemplos/diagnostico-pousada.md), [quem não entende nada e quer saber se precisa de blog e sitemap](exemplos/comecar-do-zero-assistencia.md) e [uma página escrita sem inventar dados](exemplos/pagina-sem-inventar-dados.md).

## O que ela não faz

- Não promete primeira posição, citação nem resultado rápido. SEO leva tempo.
- Não inventa nota, avaliação, preço ou número. O que falta, ela pergunta.
- Não publica sozinha e não dispensa a sua revisão.
- Não mede ChatGPT, Gemini ou Perplexity por você, se a sua IA não consegue abrir essas ferramentas. Aí ela prepara o teste e você faz.
- Não entra nas suas contas sozinha. Ela prefere API ou MCP, se você tiver, ou um arquivo exportado. Se nada disso existir, pode usar o seu navegador, com a sua permissão para cada mudança. Quem faz o login, aceita termos e paga é você.

## Como instalar

### Não quero instalar nada

Abra [copiar-e-colar.md](copiar-e-colar.md), copie o texto e cole na sua IA. É a versão resumida, sem os verificadores.

### Claude, no site ou no aplicativo do computador

1. Baixe o arquivo [seo-geo-d3.zip](seo-geo-d3.zip) (abra e clique em **Download raw file**). Não descompacte.
2. No Claude, abra **Plugins** no menu lateral, clique em **Add** e depois em **Upload plugin**. Se o seu menu mostrar **Customize**, vá em **Customize > Skills > + > Create skill > Upload a skill**.
3. Envie o arquivo.
4. Numa conversa nova, escreva: *"Use a skill seo-geo-d3 e analise meu site: [endereço]"*.

Se não aparecer, confira em **Settings > Capabilities** se a criação de arquivos está ligada. Segundo a [ajuda do Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), skills funcionam também no plano gratuito.

### Claude Code

```text
/plugin install seo-geo-d3 --marketplace diegocruzd3/skills-d3
```

### Codex, Cursor e outras ferramentas que leem skills

Com o [Node.js](https://nodejs.org) instalado, na pasta do seu projeto:

```bash
npx skills add diegocruzd3/skills-d3
```

Ou copie a pasta `plugins/seo-geo-d3/skills/seo-geo-d3` para `.agents/skills/` do seu projeto.

### ChatGPT

1. Baixe o arquivo [seo-geo-d3.zip](seo-geo-d3.zip) (abra e clique em **Download raw file**). Não descompacte.
2. Envie o ZIP numa conversa e escreva: *"Instale esta skill"*.
3. Numa conversa nova, escreva: *"Use a skill seo-geo-d3 e analise meu site: [endereço]"*.

Funcionou assim na minha conta, em 27/12/2026. Pode mudar conforme o plano e o aplicativo. Se não der certo na sua, use a [versão de copiar e colar](copiar-e-colar.md) e me conte.

## O que vem aqui

- `plugins/seo-geo-d3/skills/seo-geo-d3/SKILL.md`: o fluxo principal.
- `references/`: guias por tipo de projeto, do que falta, passo a passo, de técnica, conteúdo, IAs, confiança, medição e escala, com [as fontes](plugins/seo-geo-d3/skills/seo-geo-d3/references/fontes.md).
- `assets/`: modelos de diagnóstico, registro, página e teste nas IAs.
- `scripts/`: dois verificadores em Python 3.8 ou mais novo, sem instalar pacotes. Um lê as páginas públicas do site; o outro lê a exportação do Search Console no seu computador. Nenhum altera o site.

Também dá para usar o verificador sozinho:

```bash
python3 plugins/seo-geo-d3/skills/seo-geo-d3/scripts/verificar_site.py https://seusite.com.br
```

## Como atualizar

- **Claude, no site ou no aplicativo:** baixe o ZIP novo e envie de novo.
- **Claude Code:** `/plugin`, aba **Installed**, skill **seo-geo-d3**, **Update now**. A atualização automática vem desligada.
- **npx:** `npx skills update`

## Testou? Me conta

Esta é a versão 1, e ela melhora com o que você contar. Responda no post de lançamento, no [@DiegoCruzD3](https://x.com/DiegoCruzD3), ou peça à sua IA: *"prepare meu feedback da skill"*. Me diga:

1. Que tipo de site é o seu?
2. Onde usou e em que versão?
3. O que pediu?
4. O que ajudou?
5. O que veio errado, confuso ou faltou?

Se não ajudou, quero saber também. Não precisa mandar o endereço do site nem dado de cliente.

## Perguntas

**Serve para qualquer site?** Foi feita para isso. As regras técnicas vêm da documentação do Google e das outras plataformas, que valem para todos. Já os números que eu tenho vêm de dois sites. Se testar no seu, me conta o que aconteceu, inclusive se não ajudou.

**Preciso saber programar?** Não para o diagnóstico e os textos. Para corrigir o código, ajuda ter alguém que mexe no site, ou uma IA com acesso a ele.

**Preciso criar llms.txt?** É opcional, mas eu gosto de ter: é barato e reúne os fatos do site. O Google diz que ignora o arquivo, e eu não medi efeito nos meus projetos.

**É seguro?** Skill é instrução para a sua IA. Leia antes de instalar, esta e qualquer outra. Aqui não há senha, coleta de dados nem envio para servidor meu.

## Autor

Diego Cruz, da Agência D3. Dúvidas e resultados: [@DiegoCruzD3](https://x.com/DiegoCruzD3).

Licença [MIT](LICENSE): pode usar, mudar e distribuir, mantendo o aviso de autoria.
