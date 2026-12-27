# SEO GEO D3

Skill gratuita, em português, para analisar e melhorar um site no Google (SEO) e nas respostas das IAs, como ChatGPT, Gemini e Perplexity (GEO). Segue o Método D3: Diagnóstico, Desenvolvimento e Disciplina.

Peça, por exemplo: "analise meu site", "o que falta no meu site?", "escreva a página deste serviço" ou "me ensine o passo a passo".

## O que ela executa e acessa

- **Instruções em texto** (`SKILL.md`, guias e modelos). Elas mandam pedir permissão antes de publicar, instalar algo, mudar configurações ou usar o navegador.
- **`verificar_site.py`**: lê páginas públicas do endereço que você informar. Não envia formulários e não altera o site. Com `--testar-robos`, abre a página inicial usando o nome dos robôs de busca; use só no seu próprio site.
- **`analisar_search_console.py`**: lê, no seu computador, o arquivo que você exportou do Search Console. Não acessa a internet.

Os dois pedem Python 3.8 ou mais novo, não instalam pacotes e só gravam arquivo quando você pede. Nada é enviado ao autor.

No Claude Code:

```text
/plugin install seo-geo-d3 --marketplace diegocruzd3/skills-d3
```

Outras formas de instalar, exemplos e contato: https://github.com/diegocruzd3/skills-d3

Licença MIT. Autor: Diego Cruz, Agência D3.
