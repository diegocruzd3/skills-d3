#!/usr/bin/env python3
"""Lê a exportação do relatório de Desempenho do Search Console e aponta por onde começar.

No Search Console: Desempenho > Resultados da pesquisa > Exportar > Baixar CSV (vem um .zip).

Uso:
  python3 analisar_search_console.py exportacao.zip --marca "nome da empresa"
  python3 analisar_search_console.py depois.zip --antes antes.zip

As comparações usam o CTR típico do próprio site, não uma tabela de CTR "ideal".
Não envia nada para a internet. Precisa de Python 3.8+.
"""

import argparse
import csv
import io
import os
import re
import statistics
import sys
import unicodedata
import zipfile

FAIXAS = [(0, 3.5, "1 a 3"), (3.5, 6.5, "4 a 6"), (6.5, 10.5, "7 a 10")]
MIN_NA_FAIXA = 5


def sem_acento(t):
    return "".join(c for c in unicodedata.normalize("NFD", str(t)) if unicodedata.category(c) != "Mn").lower().strip()


def limpar(t, n=90):
    t = re.sub(r"[\s\x00-\x1f\u200b-\u200f\u202a-\u202e]+", " ", str(t)).strip().replace("|", "/").replace("`", "'")
    return t if len(t) <= n else t[: n - 1] + "…"


def numero(t):
    """Aceita 1.234, 1,234, 7,9, 7.9 e 3,1%. A exportação muda com o idioma da conta."""
    t = re.sub(r"[^\d.,-]", "", str(t))
    if "," in t and "." in t:
        t = t.replace("." if t.rfind(",") > t.rfind(".") else ",", "")
    return float(t.replace(",", ".") or 0)


def inteiro(t):
    # "12.0" é decimal; "1.000" é mil.
    return int(re.sub(r"\D", "", re.sub(r"^(\d+)\.0$", r"\1", str(t).strip())) or 0)


def coluna(cab, *pedacos):
    for i, c in enumerate(cab):
        if any(p in sem_acento(c) for p in pedacos):
            return i
    return None


def ler_tabela(texto):
    texto = texto.lstrip("\ufeff")
    primeira = texto.split("\n", 1)[0]
    sep = max(",;\t", key=primeira.count)
    linhas = [l for l in csv.reader(io.StringIO(texto), delimiter=sep) if l]
    if len(linhas) < 2:
        return None
    cab = linhas[0]
    ic, ii = coluna(cab, "clique", "click", "clic"), coluna(cab, "impress")
    ip = coluna(cab, "posi")
    if ic is None or ii is None:
        return None
    dados = []
    for l in linhas[1:]:
        if len(l) < len(cab):
            continue
        dados.append({"nome": l[0], "cliques": inteiro(l[ic]), "impressoes": inteiro(l[ii]),
                      "posicao": numero(l[ip]) if ip is not None else 0.0})
    return sem_acento(cab[0]), dados


def carregar(caminho):
    textos = []
    if zipfile.is_zipfile(caminho):
        with zipfile.ZipFile(caminho) as z:
            for info in z.infolist():
                if info.filename.lower().endswith(".csv") and info.file_size < 60 * 1024 * 1024:
                    textos.append(z.read(info).decode("utf-8", "replace"))
    else:
        with open(caminho, encoding="utf-8", errors="replace") as f:
            textos.append(f.read())
    r = {"consultas": [], "paginas": [], "dias": []}
    for t in textos:
        tabela = ler_tabela(t)
        if not tabela:
            continue
        cab, dados = tabela
        if "consulta" in cab or "quer" in cab:
            r["consultas"] = dados
        elif "pagina" in cab or "page" in cab:
            r["paginas"] = dados
        elif re.match(r"^(data|date|fecha|dia)", cab):
            r["dias"] = dados
    if not any(r.values()):
        sys.exit("Não reconheci as tabelas de %s. Exporte pelo botão Exportar do relatório de Desempenho." % caminho)
    return r


def somar(linhas):
    c, i = sum(l["cliques"] for l in linhas), sum(l["impressoes"] for l in linhas)
    pos = sum(l["posicao"] * l["impressoes"] for l in linhas) / i if i else 0
    return c, i, (100.0 * c / i if i else 0), pos


def br(v, casas=0):
    return "{:,.{c}f}".format(v, c=casas).replace(",", "#").replace(".", ",").replace("#", ".")


def total(r):
    # Consultas raras são omitidas pelo Google; por isso o total vem dos dias.
    for nome in ("dias", "paginas", "consultas"):
        if r[nome]:
            return somar(r[nome]), {"dias": "por dia", "paginas": "por página", "consultas": "por consulta (parcial)"}[nome]


def linha(l):
    return "| %s | %s | %s | %s%% | %s |" % (limpar(l["nome"]), br(l["cliques"]), br(l["impressoes"]), br(ctr(l), 1), br(l["posicao"], 1))


def tabela(titulo, explicacao, linhas, n):
    s = ["## " + titulo, "", explicacao, ""]
    if not linhas:
        return s + ["Nada relevante nesta exportação.", ""]
    s += ["| Item | Cliques | Impressões | CTR | Posição |", "| --- | --- | --- | --- | --- |"]
    return s + [linha(l) for l in linhas[:n]] + [""]


def ctr(l):
    return 100.0 * l["cliques"] / l["impressoes"] if l["impressoes"] else 0.0


def oportunidades(linhas, minimo):
    """CTR abaixo da metade do que o próprio site faz na mesma faixa de posição."""
    fracas = []
    for ini, fim, _ in FAIXAS:
        faixa = [l for l in linhas if ini <= l["posicao"] < fim and l["impressoes"] >= minimo]
        if len(faixa) < MIN_NA_FAIXA:
            continue
        # Mediana: uma página enorme com CTR ruim puxaria a média e se esconderia nela.
        tipico = statistics.median(ctr(l) for l in faixa) or somar(faixa)[2]
        fracas += [l for l in faixa if ctr(l) < tipico / 2]
    quase = [l for l in linhas if 8 <= l["posicao"] <= 20 and l["impressoes"] >= minimo]
    ordem = lambda l: -l["impressoes"]
    return sorted(fracas, key=ordem), sorted(quase, key=ordem)


def analisar(r, marcas, n, minimo):
    (c, i, taxa, pos), origem = total(r)
    s = ["# Leitura do Search Console", "",
         "Total %s: %s cliques, %s impressões, CTR de %s%%, posição média %s." % (origem, br(c), br(i), br(taxa, 1), br(pos, 1)), ""]
    cons = r["consultas"]
    if marcas and cons:
        da_marca = [l for l in cons if any(sem_acento(m) in sem_acento(l["nome"]) for m in marcas)]
        resto = [l for l in cons if l not in da_marca]
        a, b = somar(da_marca), somar(resto)
        s += ["Consultas com a marca: %s cliques. Sem a marca: %s cliques. Quem busca a marca já conhece você; o crescimento de SEO aparece no segundo grupo." % (br(a[0]), br(b[0])), ""]
        cons = resto
    for nome, linhas in (("consultas", cons), ("páginas", r["paginas"])):
        if not linhas:
            continue
        piso = minimo or max(20, int(sum(l["impressoes"] for l in linhas) * 0.002))
        fracas, quase = oportunidades(linhas, piso)
        s += tabela("%s que aparecem e recebem pouco clique" % nome.capitalize(),
                    "CTR abaixo da metade do que é típico no próprio site, na mesma faixa de posição, com pelo menos %d impressões. "
                    "Antes de mexer no título, pesquise o termo e veja quem ocupa a página: pode ser outra intenção." % piso, fracas, n)
        s += tabela("%s perto da primeira página" % nome.capitalize(),
                    "Posição média entre 8 e 20. Melhorar uma página que já aparece costuma ser um começo melhor do que criar outra.", quase, n)
    return "\n".join(s)


def comparar(antes, depois, n):
    (a, oa), (d, od) = total(antes), total(depois)
    s = ["# Search Console: antes e depois", "", "| Medida | Antes | Depois |", "| --- | --- | --- |"]
    for k, nome, casas in ((0, "Cliques", 0), (1, "Impressões", 0), (2, "CTR (%)", 1), (3, "Posição média", 1)):
        s.append("| %s | %s | %s |" % (nome, br(a[k], casas), br(d[k], casas)))
    da, dd = len(antes["dias"]), len(depois["dias"])
    s.append("")
    if da and dd and da != dd:
        s += ["**Atenção:** os períodos têm tamanhos diferentes (%d e %d dias). Exporte períodos iguais." % (da, dd), ""]
    if oa != od:
        s += ["**Atenção:** os totais vêm de tabelas diferentes (%s e %s)." % (oa, od), ""]
    for campo, nome in (("paginas", "Páginas"), ("consultas", "Consultas")):
        x = {l["nome"]: l for l in antes[campo]}
        y = {l["nome"]: l for l in depois[campo]}
        if not x or not y:
            continue
        dif = [(y.get(k, {"cliques": 0})["cliques"] - x.get(k, {"cliques": 0})["cliques"], k) for k in set(x) | set(y)]
        for titulo, lista in (("que mais subiram", sorted([t for t in dif if t[0] > 0], key=lambda t: (-t[0], t[1]))),
                              ("que mais caíram", sorted([t for t in dif if t[0] < 0]))):
            if lista:
                s += ["## %s %s em cliques" % (nome, titulo), ""] + ["- %s: %+d" % (limpar(k), v) for v, k in lista[:n]] + [""]
    s.append("O número mostra que mudou, não por quê. Época do ano, notícia, anúncio e atualização do Google também mexem nele.")
    return "\n".join(s)


def principal():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Lê a exportação do Search Console.")
    ap.add_argument("arquivo", help=".zip ou .csv exportado do Search Console")
    ap.add_argument("--antes", help="exportação do período anterior, para comparar")
    ap.add_argument("--marca", action="append", default=[], help="nome da marca; pode repetir")
    ap.add_argument("--linhas", type=int, default=15, help="linhas por tabela (padrão 15)")
    ap.add_argument("--minimo", type=int, default=0, help="mínimo de impressões (padrão: proporcional ao site)")
    args = ap.parse_args()
    for a in filter(None, (args.arquivo, args.antes)):
        if not os.path.isfile(a):
            ap.error("arquivo não encontrado: " + a)
    r = carregar(args.arquivo)
    print(comparar(carregar(args.antes), r, args.linhas) if args.antes else analisar(r, args.marca, args.linhas, args.minimo))


if __name__ == "__main__":
    principal()
