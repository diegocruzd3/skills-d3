# Casos reais

Os dois projetos do autor em que o método foi usado, em 2026. São dois sites, não uma pesquisa.

## Recadinho do Noel: loja sazonal, site pequeno

Vende mensagens personalizadas do Papai Noel. Poucas dezenas de páginas.

**O que aconteceu depois das mudanças (Observado; o Natal também empurrou a procura):**

- Uma página passou a usar as palavras da busca e ganhou uma versão grátis para imprimir. Dias depois, apareceu no Modo IA para uma pergunta em que não aparecia.
- O texto passou a dizer o prazo comum antes do máximo, e o Modo IA passou a repetir o prazo comum.
- A prévia grátis já existia, mas o texto não deixava claro. As IAs davam esse mérito a concorrentes até o site escrever com todas as letras.

**Visita e pedido por canal (Medido, temporada 2026 até 26/12, amostra pequena):**

| Canal | Visitas | Pedidos | Conversão |
| --- | --- | --- | --- |
| Assistentes de IA | 156 | 12 | 7,7% |
| Busca do Google | 921 | 15 | 1,6% |

Leia com cuidado: são 12 pedidos, e parte das pessoas podia já conhecer a marca. A maior parte dos pedidos da temporada veio de outros canais, não da busca nem da IA.

**O que deu errado:**

- Matérias ficaram fora do Google porque, em certa condição de carregamento, a página declarava a home como endereço oficial. O HTML inicial estava certo, e por isso o erro passou despercebido.
- Um tema trouxe muita impressão e quase nenhum clique, porque não era o que o site oferece.
- Matérias publicadas em cima da data não foram lidas a tempo.
- IAs repetiam um dado antigo da empresa, vindo de cópia de uma página legal.
- Base técnica certa em todas as páginas não bastou para Perplexity, Gemini e Brave recomendarem o site.

## Comparar Candidatos: dados públicos, cerca de 21 mil páginas

Organizava dados oficiais das eleições de 2026. O site saiu do ar em dezembro, depois da eleição. Os números são do Search Console, de 1º de setembro a 26 de dezembro de 2026: 2,41 mil cliques e 103 mil impressões. **A procura seguiu o calendário da eleição.** Por isso nenhum ganho pode ser creditado a uma mudança só.

**O que os números ensinam (Medido):**

| Situação | Número | Lição |
| --- | --- | --- |
| Endereço mudou e o antigo dava 404 | 93,8% das impressões iam para páginas de erro, até o redirecionamento de 17/09 | Antes de tudo, teste os endereços que já aparecem no Google |
| Troca dos endereços pelo Google | Cerca de 3 semanas para os antigos quase sumirem | Não julgue uma migração na primeira semana |
| 21 mil fichas no sitemap | 6.310 indexadas em 20/12; 14.147 "detectadas, mas não indexadas" | Conte com boa parte fora do índice |
| Página de proposta por tema e ficha geral | CTR de 3,6% e de 1,3% | A página que responde a uma pergunta específica foi mais clicada. São buscas diferentes, então não é prova de causa |
| Título refeito para quem buscava pelo número do candidato | CTR de 0,4% antes e 0,3% depois | Título certo não conserta busca em que a pessoa não quer clicar |
| Listas por cargo e estado | 2 cliques em 116 impressões, em duas listas | Lista ajuda a navegar; não conte com ela para trazer visita |

**O que se viu, sem prova de causa (Observado):**

- O ChatGPT trouxe 417 visitas no Google Analytics, 340 delas para a página inicial. Outra ferramenta contou bem menos em período parecido, e a diferença não foi explicada.
- Ninguém registrou perguntas feitas às IAs antes e depois. Sem esse registro, não dá para dizer o que levou às visitas.
- Uma página útil, a "colinha" para levar no dia de votar, espalhou-se por mensagem e rede social, quase nada pela busca.

**O que deu errado:**

- **Site fora do ar.** Houve quedas em outubro, no meio da eleição, e o robô recebeu erro, inclusive no sitemap. Não havia monitor externo para avisar.
- **Falha do banco quase virou noindex.** Depois, a última versão boa passou a continuar no ar.
- **Página de erro contraditória.** Dizia "indexar" e "não indexar", com a home como endereço oficial.
- **Robôs demais.** Em um dia de setembro, um único robô de coleta para IA fez 71% dos acessos. A imagem de compartilhamento gerada a cada acesso gastava mais da metade do processamento.
- **Login na porta.** Quem chegava da busca caía no login. Passou a ver um trecho literal, com a fonte.
- **Analytics com ponto cego.** Por privacidade, parte das páginas ficou sem medição: cerca de 42% das entradas vindas da busca.

**Tema sensível.** O site dizia o que era e o que não era, usava trecho literal com a página do documento, mantinha ordem neutra e não dava nota a candidato.

## O que se repetiu nos dois

1. O canonical da home vazou para outras páginas.
2. O Analytics não contou tudo.
3. O llms.txt foi feito e não se mediu efeito.
4. A verificação automática só nasceu depois do erro. É por isso que ela vem pronta nesta skill.
