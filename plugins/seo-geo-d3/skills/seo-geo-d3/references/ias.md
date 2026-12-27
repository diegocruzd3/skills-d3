# Ser citado pelas IAs (GEO)

## O que se sabe

- **Google (Modo IA e resumos com IA). Oficial:** vale o mesmo trabalho de SEO. A página precisa estar indexada e poder mostrar trecho. Não é preciso arquivo especial, marcação especial nem texto picado.
- **Clareza ajuda. Medido em laboratório, por terceiros:** num estudo de 2026, somar estatísticas e citações quase não mudou a chance de ser citado; reescrever a página com mais clareza mudou mais.
- **Outros sites contam. Observado por terceiros, em testes pequenos:** boa parte das menções a marcas vem de páginas de terceiros. Num dos projetos de origem, a base técnica estava certa e mesmo assim Perplexity, Gemini e Brave não o recomendavam.
- **llms.txt: opcional, mas desejável.** É barato e deixa num lugar só o que o site é, o que não é e as páginas principais. Diga as duas coisas juntas: vale fazer, e ninguém provou que traga citação; o Google diz que ignora. Ofereça depois das prioridades, sem ocupar o lugar de uma. Só entram fatos que já estão nas páginas, e precisa ser atualizado junto com elas.

Detalhes e links em [fontes.md](fontes.md).

## Robôs: três escolhas separadas

| Função | Robôs | Bloquear significa |
| --- | --- | --- |
| Busca | Googlebot, Bingbot, OAI-SearchBot (ChatGPT), PerplexityBot, Claude-SearchBot | Pode não aparecer nas respostas |
| Visita a pedido do usuário | ChatGPT-User, Claude-User, Perplexity-User | A IA pode não conseguir abrir a página; alguns não seguem o robots.txt |
| Treino | GPTBot, ClaudeBot | Conteúdo fora do treino; não tira da busca |
| Treino e respostas do Gemini | Google-Extended | Conteúdo fora do treino e também fora das respostas que o Gemini monta com páginas do Google. **Oficial:** não muda a presença nem a posição na Busca |

Esta tabela fala de permissão. Robô liberado não quer dizer que ele visitou, usou ou recomenda o site. O Google-Extended não controla o Modo IA nem os resumos com IA da Busca: esses têm um controle próprio no Search Console.

Bloquear treino é escolha do dono, não erro. Pergunte antes de mudar. Mudança no robots.txt leva cerca de um dia para valer na busca do ChatGPT.

## O que fazer, em ordem

1. Base técnica certa ([tecnico.md](tecnico.md)).
2. Página que responde à pergunta inteira, com fatos que dá para citar ([conteudo.md](conteudo.md)).
3. Os mesmos fatos em todo lugar: site, perfis, cadastros. IA repete dado velho que ficou numa página legal ou rede social ([confianca.md](confianca.md)).
4. Presença verdadeira fora do site.
5. llms.txt, se quiser.
6. Testar, anotar e corrigir. Faça o primeiro teste **antes** de mudar qualquer coisa. Num dos projetos isso não foi feito, e hoje não dá para saber o que trouxe as visitas do ChatGPT.

## Como testar

**Monte de seis a dez perguntas**, em quatro tipos:

- Sem marca, com intenção de compra: "onde faço X com Y no Brasil?"
- Sem marca, com problema: "como resolvo Z de última hora?"
- Comparação: "quais as melhores opções de X? compare preço e prazo."
- Com a marca: "a empresa W é confiável? quanto custa?"

**Regras do teste:**

- Use conversa nova, sem login ou com conta que não conheça o projeto. Memória e histórico favorecem a sua marca. Se a conta sabe que o site é seu, descarte.
- Escreva a pergunta igual todas as vezes. Não cite a sua marca nas perguntas sem marca.
- Confirme que a IA pesquisou na web. Sem fonte, a resposta veio da memória dela.
- Repita em pelo menos três dias diferentes. **Observado:** a mesma pergunta mudou o site de 1º para ausente e de volta a 1º em poucos dias. Uma leitura isolada não prova nada.
- Guarde o print ou o link.

**Anote:** data, IA, com ou sem login, pergunta, se citou o site, posição, endereço citado, quem mais apareceu, o que disse de errado.

**Leia assim:**

| Resultado | Próximo passo |
| --- | --- |
| Nem com a marca ela acha o site | Indexação e robôs |
| Acha pela marca, não recomenda sem ela | Conteúdo para essa pergunta e presença externa |
| Cita com fato errado | Ache de onde veio e corrija na origem; depois peça nova indexação |
| Cita concorrente | Abra a página citada. O que ela responde que a sua não responde? |

## O que não fazer

- Texto escondido ou instruções para a IA dentro da página.
- Menções compradas, avaliações falsas, perfis falsos em fóruns.
- Dezenas de páginas quase iguais, uma por pergunta.
- Dizer "somos os mais recomendados pela IA" com base num print.
