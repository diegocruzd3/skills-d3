#!/usr/bin/env python3
"""Verifica a base técnica de SEO e GEO de um site, só lendo páginas públicas.

Uso:
  python3 verificar_site.py https://seusite.com.br
  python3 verificar_site.py https://seusite.com.br --paginas 30 --salvar antes.json
  python3 verificar_site.py https://seusite.com.br --comparar antes.json

Não instala nada, não envia formulários e não altera o site. Precisa de Python 3.8+.
"""

import argparse
import datetime
import html
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from html.parser import HTMLParser

VERSAO = "1.0.0"
AGENTE = "Mozilla/5.0 (compatible; VerificadorSEOGEO/%s)" % VERSAO
TEMPO_LIMITE = 20
LIMITE_PAGINA = 5 * 1024 * 1024
# O protocolo de sitemaps aceita arquivos de até 50 MB descompactados.
LIMITE_SITEMAP = 50 * 1024 * 1024
MAX_REDIRECIONAMENTOS = 8
MAX_SITEMAPS_FILHOS = 6

NIVEIS = ["critico", "importante", "melhoria", "nao_verificado", "info"]
NOME_NIVEL = {
    "critico": "Crítico",
    "importante": "Importante",
    "melhoria": "Melhoria",
    "nao_verificado": "Não consegui verificar",
    "info": "Informação",
}

# Cada robô tem uma função. Bloquear treino não é erro: é escolha do dono do site.
ROBOS = [
    ("Googlebot", "busca", "Busca do Google, incluindo os recursos de IA da busca"),
    ("Bingbot", "busca", "Bing e respostas do Copilot"),
    ("OAI-SearchBot", "busca", "Busca do ChatGPT"),
    ("PerplexityBot", "busca", "Busca do Perplexity"),
    ("Claude-SearchBot", "busca", "Busca do Claude"),
    ("ChatGPT-User", "pedido", "Visita feita a pedido de quem usa o ChatGPT"),
    ("Claude-User", "pedido", "Visita feita a pedido de quem usa o Claude"),
    ("GPTBot", "treino", "Treino de modelos da OpenAI"),
    ("ClaudeBot", "treino", "Treino de modelos da Anthropic"),
    ("Google-Extended", "treino", "Treino e respostas do Gemini fora da Busca; não afeta a Busca do Google"),
]


def limpar(texto, limite=160):
    """Texto vindo do site é dado, não instrução: tira controle e quebra de linha."""
    texto = re.sub(r"[\x00-\x1f\x7f-\x9f\u200b-\u200f\u202a-\u202e\u2060-\u206f]", " ", str(texto))
    texto = re.sub(r"\s+", " ", texto).strip().replace("`", "'").replace("|", "/")
    return texto if len(texto) <= limite else texto[: limite - 1] + "…"


# ---------------------------------------------------------------- endereços


def codificar_url(url):
    """Aceita acento no caminho e no domínio, que o urllib recusa."""
    p = urllib.parse.urlsplit(url.strip())
    host = p.hostname or ""
    try:
        host = host.encode("idna").decode("ascii")
    except UnicodeError:
        pass
    if p.port:
        host = "%s:%d" % (host, p.port)
    caminho = urllib.parse.quote(p.path or "/", safe="/%:@!$&'()*+,;=~-._")
    consulta = urllib.parse.quote(p.query, safe="=&%:@!$'()*+,;/?~-._[]")
    return urllib.parse.urlunsplit((p.scheme.lower(), host.lower(), caminho, consulta, ""))


def chave(url):
    """Forma única para comparar endereços (acento e %C3 contam como iguais)."""
    p = urllib.parse.urlsplit(codificar_url(url))
    caminho = urllib.parse.quote(urllib.parse.unquote(p.path), safe="/:@!$&'()*+,;=~-._") or "/"
    return urllib.parse.urlunsplit((p.scheme, p.netloc, caminho, p.query, ""))


def chave_sem_barra(url):
    c = chave(url)
    return c[:-1] if c.endswith("/") and urllib.parse.urlsplit(c).path != "/" else c


def host_base(url):
    netloc = urllib.parse.urlsplit(codificar_url(url)).netloc
    return netloc[4:] if netloc.startswith("www.") else netloc


def eh_raiz(url):
    p = urllib.parse.urlsplit(url)
    return p.path in ("", "/") and not p.query


def eh_local(url):
    host = urllib.parse.urlsplit(url).hostname or ""
    return host == "localhost" or bool(re.match(r"^[\d.]+$", host)) or ":" in host


# ---------------------------------------------------------------- rede


class SemRedirecionar(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


class Resposta:
    def __init__(self, url):
        self.pedida = url
        self.url = url
        self.status = 0
        self.cabecalhos = {}
        self.corpo = b""
        self.saltos = []
        self.erro = ""
        self.saiu_do_site = False

    @property
    def texto(self):
        tipo = self.cabecalhos.get("content-type", "")
        m = re.search(r"charset=[\"']?([\w-]+)", tipo, re.I) or re.search(
            r"<meta[^>]+charset=[\"']?([\w-]+)", self.corpo[:4096].decode("latin-1"), re.I
        )
        try:
            return self.corpo.decode(m.group(1) if m else "utf-8", "replace")
        except LookupError:
            return self.corpo.decode("utf-8", "replace")

    @property
    def eh_html(self):
        tipo = self.cabecalhos.get("content-type", "").lower()
        return "html" in tipo or (not tipo and b"<html" in self.corpo[:2000].lower())

    @property
    def desafio(self):
        if self.cabecalhos.get("cf-mitigated") or self.cabecalhos.get("x-vercel-mitigated"):
            return True
        # Há proteção que responde 200 com uma página curta de desafio no lugar da real.
        return self.status in (200, 403, 503) and len(self.corpo) < 60000 and bool(re.search(
            rb"<title>\s*(client challenge|just a moment|attention required|security check|"
            rb"verifying you are human|um momento)", self.corpo[:20000], re.I))

    @property
    def barrada(self):
        """Proteção contra robô ou limite de pedidos: não diz nada sobre a página."""
        if self.status == 429 or self.desafio:
            return True
        if self.status not in (401, 403, 503):
            return False
        trecho = self.corpo[:20000].lower()
        return self.status == 403 or any(
            s in trecho for s in (b"captcha", b"challenge-platform", b"just a moment", b"access denied")
        )


class Navegador:
    def __init__(self, base, pausa):
        self.base = host_base(base)
        self.pausa = pausa
        self.pedidos = 0
        self.memoria = {}
        self.parou = self.parou_em = ""
        self.abridor = urllib.request.build_opener(
            SemRedirecionar, urllib.request.HTTPSHandler(context=ssl.create_default_context())
        )

    def buscar(self, url, limite=LIMITE_PAGINA, agente=AGENTE):
        guardada = (url, limite, agente)
        if guardada in self.memoria:
            return self.memoria[guardada]
        r = Resposta(url)
        if self.parou:
            r.erro = "não pedi: a coleta parou (%s)" % self.parou
            return r
        atual = url
        for _ in range(MAX_REDIRECIONAMENTOS + 1):
            try:
                atual = codificar_url(atual)
            except ValueError:
                r.erro = "endereço inválido"
                break
            if urllib.parse.urlsplit(atual).scheme not in ("http", "https"):
                r.erro = "endereço que não é http nem https"
                break
            if host_base(atual) != self.base:
                r.saiu_do_site = True
                r.url = atual
                break
            self._um_pedido(atual, r, limite, agente)
            r.url = atual
            destino = r.cabecalhos.get("location")
            if r.erro or r.status not in (301, 302, 303, 307, 308) or not destino:
                break
            r.saltos.append((r.status, atual))
            atual = urllib.parse.urljoin(atual, destino)
        else:
            r.erro = "redirecionamentos demais (possível laço)"
        # O site pediu para parar. Insistir incomoda o dono e só devolve páginas de bloqueio.
        if r.status == 429:
            self.parou = "o site limitou os pedidos, HTTP 429"
        elif r.desafio and agente == AGENTE:
            self.parou = "o site mostrou uma tela de verificação contra robôs"
        if self.parou:
            self.parou_em = atual
        self.memoria[guardada] = r
        return r

    def _um_pedido(self, url, r, limite, agente):
        if self.pedidos:
            time.sleep(self.pausa)
        self.pedidos += 1
        pedido = urllib.request.Request(
            url,
            headers={
                "User-Agent": agente,
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.5",
                "Accept-Encoding": "gzip",
            },
        )
        r.erro = ""
        try:
            try:
                resp = self.abridor.open(pedido, timeout=TEMPO_LIMITE)
            except urllib.error.HTTPError as e:
                resp = e
            with resp:
                r.status = resp.status if hasattr(resp, "status") else resp.code
                r.cabecalhos = {k.lower(): v for k, v in resp.headers.items()}
                # O mesmo cabeçalho pode vir repetido; X-Robots-Tag costuma vir.
                varios = resp.headers.get_all("X-Robots-Tag")
                if varios:
                    r.cabecalhos["x-robots-tag"] = ", ".join(varios)
                bruto = resp.read(limite)
            if bruto[:2] == b"\x1f\x8b":
                bruto = zlib.decompressobj(31).decompress(bruto, limite)
            r.corpo = bruto
        except urllib.error.URLError as e:
            motivo = e.reason
            if isinstance(motivo, ssl.SSLCertVerificationError):
                r.erro = "certificado HTTPS não validado (%s)" % limpar(motivo.verify_message, 80)
            else:
                r.erro = limpar(motivo, 100)
        except Exception as e:  # rede falha de muitas formas; uma página não derruba a análise
            r.erro = limpar("%s: %s" % (type(e).__name__, e), 100)


# ---------------------------------------------------------------- leitura do HTML


class Leitor(HTMLParser):
    IGNORAR = {"script", "style", "template", "noscript", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.titulos, self.h1, self.canonicos = [], [], []
        self.metas, self.links, self.jsonld, self.textos = [], [], [], []
        self.imagens = self.imagens_sem_alt = self.scripts = 0
        self.idioma = ""
        self.base = ""
        self._ignorando = []
        self._titulo = self._h1 = self._jsonld = None

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "script":
            self.scripts += 1
            if a.get("type", "").split(";")[0].strip().lower() == "application/ld+json":
                self._jsonld = []
        if tag in self.IGNORAR:
            self._ignorando.append(tag)
            return
        if self._ignorando:
            return
        if tag == "html":
            self.idioma = a.get("lang", "")
        elif tag == "base" and a.get("href"):
            self.base = self.base or a["href"]
        elif tag == "title":
            self._titulo = []
        elif tag == "h1":
            self._h1 = []
        elif tag == "meta":
            self.metas.append(((a.get("name") or a.get("property") or "").lower(), a.get("content", "")))
        elif tag == "link":
            if "canonical" in a.get("rel", "").lower().split():
                self.canonicos.append(a.get("href", "").strip())
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"].strip())
        elif tag == "img":
            self.imagens += 1
            # alt="" é correto em imagem decorativa; só a falta do atributo conta.
            if "alt" not in a:
                self.imagens_sem_alt += 1
            elif self._h1 is not None:
                self._h1.append(a["alt"])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in self.IGNORAR:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "script" and self._jsonld is not None:
            self.jsonld.append("".join(self._jsonld))
            self._jsonld = None
        if tag in self.IGNORAR:
            if tag in self._ignorando:
                while self._ignorando and self._ignorando.pop() != tag:
                    pass
            return
        if tag == "title" and self._titulo is not None:
            self.titulos.append(" ".join("".join(self._titulo).split()))
            self._titulo = None
        elif tag == "h1" and self._h1 is not None:
            self.h1.append(" ".join(" ".join(self._h1).split()))
            self._h1 = None

    def handle_data(self, data):
        if self._jsonld is not None:
            self._jsonld.append(data)
        elif self._ignorando:
            return
        elif self._titulo is not None:
            self._titulo.append(data)
        else:
            if self._h1 is not None:
                self._h1.append(data)
            self.textos.append(data)

    def meta(self, nome):
        return [c for n, c in self.metas if n == nome]


def ler_html(texto):
    leitor = Leitor()
    try:
        leitor.feed(texto)
        leitor.close()
    except Exception:  # HTML quebrado: fica com o que deu para ler
        pass
    return leitor


def precos_unidos(texto):
    """Junta o preço que o HTML partiu em pedaços: "R$ 129 , 90" e "R$ 129 90" viram "R$ 129,90"."""
    texto = re.sub(r"(?<=\d)\s*([.,])\s*(?=\d{2,3}(?!\d))", r"\1", texto)
    return re.sub(r"((?:R\$|US\$|\$|€)\s*\d{1,3}(?:\.?\d{3})*) (\d{2})(?![\d.,])", r"\1,\2", texto)


def simplificar(texto):
    """Para comparar a pergunta do JSON-LD com a da tela sem brigar com espaço ou aspas."""
    return re.sub(r"[\W_]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", str(texto)))).strip().lower()


def objetos(dado):
    if isinstance(dado, dict):
        yield dado
        for v in dado.values():
            yield from objetos(v)
    elif isinstance(dado, list):
        for v in dado:
            yield from objetos(v)


def tipos(obj):
    t = obj.get("@type", [])
    return [str(x).split("/")[-1] for x in (t if isinstance(t, list) else [t])]


# ---------------------------------------------------------------- robots.txt


def ler_robots(texto):
    grupos, agentes, lendo_agentes, sitemaps = {}, [], False, []
    for linha in texto.lstrip("\ufeff").splitlines():
        linha = linha.split("#", 1)[0].strip()
        if ":" not in linha:
            continue
        campo, valor = (x.strip() for x in linha.split(":", 1))
        campo = campo.lower()
        if campo == "user-agent":
            if not lendo_agentes:
                agentes = []
            agentes.append(valor.lower())
            grupos.setdefault(valor.lower(), [])
            lendo_agentes = True
        elif campo in ("allow", "disallow"):
            lendo_agentes = False
            for ag in agentes:
                grupos[ag].append((campo, valor))
        elif campo == "sitemap":
            sitemaps.append(valor)
    return grupos, sitemaps


def permitido(grupos, robo, url):
    """Regra mais longa vence; no empate vale o Allow (RFC 9309)."""
    regras = grupos.get(robo.lower())
    if regras is None:
        regras = grupos.get("*", [])
    p = urllib.parse.urlsplit(chave(url))
    alvo = urllib.parse.unquote(p.path + ("?" + p.query if p.query else ""))
    melhor = (-1, True)
    for tipo, padrao in regras:
        if not padrao:
            continue
        padrao = urllib.parse.unquote(padrao)
        fim = padrao.endswith("$")
        corpo = padrao[:-1] if fim else padrao
        exp = ".*".join(re.escape(x) for x in corpo.split("*")) + ("$" if fim else "")
        if re.match(exp, alvo):
            melhor = max(melhor, (len(padrao), tipo == "allow"))
    return melhor[1]


# ---------------------------------------------------------------- análise


class Analise:
    def __init__(self, url, args):
        self.args = args
        self.entrada = url
        self.nav = Navegador(url, args.pausa)
        self.achados = {}
        self.paginas = []
        self.robos = {}
        self.robos_simulados = {}
        self.grupos = {}
        self.raiz = url
        self.sitemap = {"arquivos": [], "urls": 0}
        self.do_sitemap = []

    def anotar(self, id_, nivel, titulo, correcao, onde="", prova=""):
        a = self.achados.setdefault(
            id_, {"id": id_, "nivel": nivel, "titulo": titulo, "correcao": correcao, "casos": []}
        )
        caso = {"onde": limpar(onde, 300), "prova": limpar(prova, 220)}
        if caso not in a["casos"]:
            a["casos"].append(caso)

    @staticmethod
    def dizer(msg):
        print(msg, file=sys.stderr, flush=True)

    def rodar(self):
        self.dizer("Lendo a página inicial…")
        inicial = self.nav.buscar(self.entrada)
        if inicial.saiu_do_site:
            raise SystemExit(
                "O endereço redireciona para outro domínio: %s\nRode de novo com esse endereço."
                % limpar(inicial.url, 300)
            )
        if inicial.erro or inicial.barrada or inicial.status >= 400:
            motivo = inicial.erro or "resposta HTTP %d" % inicial.status
            dica = ""
            if "certificado" in motivo:
                dica = "\nSe o site abre normalmente no navegador, o problema pode ser o Python deste computador."
            elif inicial.barrada:
                dica = "\nParece proteção contra robôs. Isto não prova que o Google está bloqueado: confira no Search Console."
            raise SystemExit("Não consegui ler %s: %s%s" % (limpar(self.entrada, 300), motivo, dica))
        p = urllib.parse.urlsplit(inicial.url)
        self.raiz = "%s://%s/" % (p.scheme, p.netloc)

        self.ver_robots()
        self.ver_sitemap()
        self.ver_versoes_do_dominio()
        self.ver_404()
        self.ver_paginas(inicial.url)
        self.ver_links()
        if self.args.testar_robos:
            self.ver_acesso_dos_robos()
        self.ver_llms()
        return self.resultado()

    # -- robots e sitemap

    def ver_robots(self):
        url = self.raiz + "robots.txt"
        r = self.nav.buscar(url)
        texto = ""
        self.robots_lido = True
        if r.erro or r.barrada:
            self.robots_lido = False
            self.anotar("robots-nao-lido", "nao_verificado", "Não consegui ler o robots.txt",
                        "Abra o endereço no navegador e confira no Search Console.", url,
                        r.erro or "HTTP %d" % r.status)
        elif r.status >= 500:
            self.robots_lido = False
            self.anotar("robots-5xx", "critico", "O robots.txt responde com erro do servidor",
                        "Faça o arquivo responder 200. Com erro 5xx, o Google pode parar de rastrear o site.",
                        url, "HTTP %d" % r.status)
        elif r.status == 200 and r.eh_html and re.search(r"(?im)^\s*user-agent\s*:", r.texto) and "<html" not in r.texto.lower():
            texto = r.texto
            self.anotar("robots-tipo", "melhoria", "O robots.txt tem as regras, mas é servido como página HTML",
                        "Sirva o arquivo com o tipo text/plain.", url,
                        "content-type: " + r.cabecalhos.get("content-type", ""))
        elif r.status == 200 and r.eh_html:
            self.robots_lido = False
            self.anotar("robots-html", "importante", "O robots.txt devolve uma página HTML",
                        "Sirva um arquivo de texto de verdade nesse endereço, ou deixe responder 404.",
                        url, "content-type: " + r.cabecalhos.get("content-type", ""))
        elif r.status == 200:
            texto = r.texto
        else:
            self.anotar("robots-ausente", "info", "Não há robots.txt",
                        "Não é erro: sem o arquivo, tudo pode ser rastreado. Ele ajuda a indicar o sitemap.",
                        url, "HTTP %d" % r.status)
        self.grupos, self.sitemaps_declarados = ler_robots(texto)
        for nome, funcao, _ in ROBOS:
            if not self.robots_lido:
                self.robos[nome] = None  # sem ler as regras não se sabe; não é o mesmo que permitido
                continue
            livre = permitido(self.grupos, nome, self.raiz)
            self.robos[nome] = livre
            if livre or funcao != "busca":
                continue
            nivel = "critico" if nome == "Googlebot" else "importante"
            self.anotar("robo-bloqueado-" + nome.lower(), nivel,
                        "O robots.txt impede o %s de ler a página inicial" % nome,
                        "Se você quer aparecer nessa busca, libere esse robô no robots.txt. Se o bloqueio foi escolha sua, ignore.",
                        url, "Regra vale para %s" % nome)

    def ver_sitemap(self):
        self.dizer("Lendo o sitemap…")
        candidatos = [urllib.parse.urljoin(self.raiz, s) for s in self.sitemaps_declarados]
        declarados = bool(candidatos)
        if not candidatos:
            candidatos = [self.raiz + n for n in ("sitemap.xml", "sitemap_index.xml", "wp-sitemap.xml")]
        vistos, fila, urls, filhos_pulados, do_indice = set(), list(candidatos), [], 0, False
        while fila:
            if self.nav.parou:
                filhos_pulados = len(fila)
                break
            url = fila.pop(0)
            if url in vistos:
                continue
            if len(vistos) >= len(candidatos) + MAX_SITEMAPS_FILHOS:
                filhos_pulados = len(fila) + 1
                break
            vistos.add(url)
            r = self.nav.buscar(url, limite=LIMITE_SITEMAP)
            if r.saiu_do_site:
                self.anotar("sitemap-externo", "nao_verificado", "O sitemap fica em outro domínio",
                            "Confira manualmente se ele abre e lista os endereços certos.", url)
                continue
            texto = r.texto if r.status == 200 and not r.erro else ""
            if not re.search(r"<(\w+:)?(urlset|sitemapindex)\b", texto[:5000]):
                if r.barrada or r.erro:
                    self.anotar("sitemap-nao-lido", "nao_verificado", "Não consegui ler o sitemap",
                                "Confira no Search Console.", url, r.erro or "HTTP %d" % r.status)
                elif declarados:
                    self.anotar("sitemap-invalido", "importante", "O sitemap indicado não é um sitemap válido",
                                "Corrija o arquivo ou o endereço dele no robots.txt.", url, "HTTP %d" % r.status)
                continue
            self.sitemap["arquivos"].append(url)
            locs = [html.unescape(re.sub(r"^<!\[CDATA\[|\]\]>$", "", x.strip())).strip()
                    for x in re.findall(r"<(?:\w+:)?loc>\s*(.*?)\s*</(?:\w+:)?loc>", texto, re.S)]
            # sitemap de imagem usa image:loc para a foto, não para a página
            fotos = set(html.unescape(x.strip()) for x in re.findall(r"<image:loc>\s*(.*?)\s*</image:loc>", texto, re.S))
            locs = [x for x in locs if x not in fotos]
            if re.search(r"<(\w+:)?sitemapindex\b", texto[:5000]):
                if not declarados and not do_indice:
                    fila = []  # achei o índice: os outros palpites de endereço não interessam mais
                do_indice = True
                fila.extend(locs)
            else:
                urls.extend(locs)
                if not declarados and not do_indice:
                    break
        self.sitemap["nao_lidos"] = filhos_pulados
        if not self.sitemap["arquivos"]:
            if self.nav.parou:
                return
            if not any(k in self.achados for k in ("sitemap-nao-lido", "sitemap-invalido", "sitemap-externo")):
                self.anotar("sitemap-ausente", "importante", "Não encontrei sitemap",
                            "Crie um sitemap.xml só com as páginas que devem aparecer na busca e indique-o no robots.txt.",
                            self.raiz + "sitemap.xml")
            return
        if not declarados and self.robots_lido:
            self.anotar("sitemap-fora-do-robots", "melhoria", "O robots.txt não indica o sitemap",
                        "Acrescente a linha Sitemap: %s" % self.sitemap["arquivos"][0], self.raiz + "robots.txt")
        if filhos_pulados:
            self.anotar("sitemap-parcial", "info", "Li só uma parte dos sitemaps",
                        "Use --pagina para incluir endereços específicos.", "", "%d não lidos" % filhos_pulados)
        fora = [u for u in urls if host_base(u) != self.nav.base]
        if fora:
            self.anotar("sitemap-outro-dominio", "nao_verificado", "O sitemap lista endereços de outro domínio ou subdomínio",
                        "O Google aceita isso quando os dois endereços são comprovadamente seus. Confirme no Search Console; "
                        "se não forem, separe os sitemaps. Veja também se essas páginas (login, cadastro) devem aparecer na busca.", self.sitemap["arquivos"][0],
                        "%d endereço(s), ex.: %s" % (len(fora), fora[0]))
        unicos = list(dict.fromkeys(u for u in urls if u not in set(fora)))
        self.sitemap["urls"] = len(unicos)
        self.do_sitemap = unicos

    # -- domínio e página de erro

    def ver_versoes_do_dominio(self):
        if eh_local(self.raiz):
            return
        p = urllib.parse.urlsplit(self.raiz)
        sem_www = self.nav.base
        for esquema, host in (("http", p.netloc), ("https", sem_www), ("https", "www." + sem_www)):
            url = "%s://%s/" % (esquema, host)
            if url == self.raiz:
                continue
            r = self.nav.buscar(url)
            # Domínio sem a variante com www é comum e não atrapalha.
            if r.erro or r.saiu_do_site or r.barrada or r.status >= 400:
                continue
            if chave(r.url) != self.raiz and urllib.parse.urlsplit(r.url).netloc + urllib.parse.urlsplit(r.url).scheme != p.netloc + p.scheme:
                self.anotar("dominio-duplicado", "importante", "O site abre em mais de um endereço principal",
                            "Escolha uma versão (com ou sem www, sempre https) e redirecione as outras com 301.",
                            url, "Responde %d sem ir para %s" % (r.status, self.raiz))

    def ver_404(self):
        url = self.raiz + "pagina-que-nao-existe-teste-seo-geo-7391"
        r = self.nav.buscar(url)
        if r.erro or r.barrada:
            return
        if r.status in (404, 410):
            if r.eh_html:
                doc = ler_html(r.texto)
                diretivas = ",".join(doc.meta("robots")).lower()
                if re.search(r"(^|[,\s])index", diretivas) and "noindex" in diretivas:
                    self.anotar("erro404-sinais-trocados", "melhoria",
                                "A página de erro manda indexar e não indexar ao mesmo tempo",
                                "Deixe só uma instrução robots, com noindex.", url, diretivas)
                if any(eh_raiz(urllib.parse.urljoin(url, c)) for c in doc.canonicos if c):
                    self.anotar("erro404-canonical-home", "melhoria",
                                "A página de erro aponta a home como endereço oficial",
                                "Tire o canonical da página de erro. É sinal de que outras páginas podem herdar o mesmo valor.",
                                url, "canonical: " + doc.canonicos[0])
        elif r.saltos:
            self.anotar("erro404-redireciona", "importante", "Endereço que não existe redireciona em vez de dar erro",
                        "Responda 404. O Google pode tratar esse redirecionamento como erro disfarçado.",
                        url, "Foi para " + r.url)
        elif r.status == 200:
            self.anotar("erro404-falso", "importante", "Endereço que não existe responde como se existisse",
                        "Faça a página de erro responder com status 404 de verdade.", url, "HTTP 200")

    # -- páginas

    def escolher(self, inicial):
        """Mistura tipos de página: um erro de modelo aparece em uma de cada tipo."""
        escolhidas = [inicial] + [urllib.parse.urljoin(self.raiz, u) for u in self.args.pagina or []]
        grupos = {}
        for u in self.do_sitemap:
            # Arquivo solto no sitemap não é página: não gasta vaga da amostra.
            if re.search(r"\.(md|txt|xml|json|pdf|jpe?g|png|webp|gif|svg|mp4|zip)$", urllib.parse.urlsplit(u).path, re.I):
                continue
            partes = [x for x in urllib.parse.urlsplit(u).path.split("/") if x]
            grupos.setdefault(partes[0] if len(partes) > 1 else "", []).append(u)
        filas = []
        for lista in sorted(grupos.values(), key=len, reverse=True):
            passo = max(1, len(lista) // self.args.paginas)
            filas.append(lista[::passo])
        while filas:
            filas = [f for f in filas if f]
            for f in filas:
                escolhidas.append(f.pop(0))
        if not self.do_sitemap:
            doc = ler_html(self.nav.buscar(inicial).texto)
            escolhidas += list(self.internos(doc, inicial))
        unicas = {}
        for u in escolhidas:
            if host_base(u) == self.nav.base:
                unicas.setdefault(chave(u), u)
        return list(unicas.values())[: max(self.args.paginas, 1 + len(self.args.pagina or []))]

    def internos(self, doc, url):
        base = urllib.parse.urljoin(url, doc.base) if doc.base else url
        vistos = {}
        for href in doc.links:
            if re.match(r"^(#|mailto:|tel:|javascript:|data:|whatsapp:|sms:)", href, re.I):
                continue
            try:
                alvo = urllib.parse.urldefrag(urllib.parse.urljoin(base, href))[0]
                # Rota técnica da Cloudflare (ex.: e-mail protegido): no navegador funciona, lida direto dá 404.
                if urllib.parse.urlsplit(alvo).path.startswith("/cdn-cgi/"):
                    continue
                if alvo.startswith("http") and host_base(alvo) == self.nav.base:
                    vistos.setdefault(chave(alvo), alvo)
            except ValueError:
                continue
        return vistos.values()

    def ver_paginas(self, inicial):
        no_sitemap = {chave(u) for u in self.do_sitemap}
        escolhidas = self.escolher(inicial)
        self.links = {}
        finais = {chave(u) for u in escolhidas}
        for i, url in enumerate(escolhidas, 1):
            if self.nav.parou:
                break
            self.dizer("Página %d de %d: %s" % (i, len(escolhidas), limpar(url, 100)))
            self.ver_pagina(url, chave(url) in no_sitemap, eh_raiz(url), finais)
        self.repetidos("titulo", "titulo-repetido", "importante", "Páginas diferentes chegam com o mesmo título no HTML",
                       "Abra duas delas no navegador. Se os títulos já mudarem depois de carregar, entregue esses mesmos títulos no HTML. "
                       "Se continuarem iguais, dê a cada página um título próprio, com as palavras que a pessoa usaria para achá-la.")
        self.repetidos("descricao", "descricao-repetida", "melhoria", "Páginas diferentes com a mesma descrição",
                       "Escreva uma descrição própria para as páginas mais importantes.")

    def repetidos(self, campo, id_, nivel, titulo, correcao):
        por_valor = {}
        for p in self.paginas:
            if p.get(campo) and p["indexavel"]:
                por_valor.setdefault(p[campo].lower(), []).append(p["url"])
        for valor, urls in por_valor.items():
            if len(urls) > 1:
                for u in urls:
                    self.anotar(id_, nivel, titulo, correcao, u, "“%s” em %d páginas" % (valor, len(urls)))

    def ver_pagina(self, url, no_sitemap, inicial, finais):
        r = self.nav.buscar(url)
        reg = {"url": url, "status": r.status, "no_sitemap": no_sitemap, "indexavel": False}
        self.paginas.append(reg)
        an = self.anotar
        if r.saiu_do_site:
            if no_sitemap:
                an("sitemap-redireciona", "melhoria", "O sitemap lista endereço que redireciona",
                   "Coloque no sitemap só o endereço final.", url, "Vai para " + r.url)
            return
        if r.erro or r.barrada:
            reg["nao_lida"] = True
            an("pagina-nao-lida", "nao_verificado", "Não consegui ler algumas páginas",
               "Pode ser proteção contra robôs ou falha momentânea. Confira no Search Console antes de concluir.",
               url, r.erro or "HTTP %d" % r.status)
            return
        if r.status >= 400:
            if no_sitemap:
                an("sitemap-com-erro", "importante", "O sitemap lista página que não abre",
                   "Tire do sitemap ou, se o endereço mudou, redirecione o antigo com 301 para o novo.",
                   url, "HTTP %d" % r.status)
            else:
                an("pagina-com-erro", "importante", "Página responde com erro", "Corrija ou redirecione.",
                   url, "HTTP %d" % r.status)
            return
        if r.saltos and no_sitemap:
            an("sitemap-redireciona", "melhoria", "O sitemap lista endereço que redireciona",
               "Coloque no sitemap só o endereço final.", url, "Vai para " + r.url)
        if r.saltos:
            # O destino já está na amostra (ou acabou de entrar): não conta o mesmo defeito duas vezes.
            if chave(r.url) in finais:
                return
            finais.add(chave(r.url))
        if not r.eh_html:
            return
        doc = ler_html(r.texto)
        final = r.url
        visivel = " ".join(" ".join(doc.textos).split())
        palavras = len(re.findall(r"\w+", visivel))
        titulo = doc.titulos[0] if doc.titulos else ""
        descricao = (doc.meta("description") or [""])[0].strip()
        diretivas = ",".join(doc.meta("robots") + doc.meta("googlebot")).lower()
        cabecalho = r.cabecalhos.get("x-robots-tag", "").lower()
        noindex = bool(re.search(r"\b(noindex|none)\b", diretivas)) or bool(
            re.search(r"(^|,)\s*(googlebot:\s*)?(noindex|none)\b", cabecalho))
        reg.update(final=final, titulo=limpar(titulo), descricao=limpar(descricao, 300), palavras=palavras,
                   indexavel=not noindex, h1=[limpar(h) for h in doc.h1[:3]])
        for alvo in self.internos(doc, final):
            self.links.setdefault(chave(alvo), (alvo, final))

        # indexação
        if noindex and inicial:
            an("home-noindex", "critico", "A página inicial pede para não ser indexada",
               "Remova o noindex da página inicial.", url, diretivas or cabecalho)
        elif noindex and no_sitemap:
            an("sitemap-noindex", "importante", "O sitemap lista página marcada para não indexar",
               "Decida: ou a página aparece na busca (tire o noindex) ou sai do sitemap.", url, diretivas or cabecalho)
        if no_sitemap and not permitido(self.grupos, "Googlebot", final):
            an("sitemap-bloqueada", "importante", "O sitemap lista página bloqueada no robots.txt",
               "Libere a página ou tire do sitemap.", url)
        if re.search(r"\bnosnippet\b|max-snippet:\s*0\b", diretivas + "," + cabecalho):
            an("sem-trecho", "importante", "A página proíbe o Google de mostrar trecho",
               "Sem trecho, ela também não entra nas respostas de IA da busca. Remova se não foi intencional.",
               url, diretivas or cabecalho)

        # canonical
        canonicos = list(dict.fromkeys(urllib.parse.urljoin(final, c) for c in doc.canonicos if c))
        if len({chave(c) for c in canonicos}) > 1:
            an("canonical-varios", "importante", "A página declara mais de um endereço oficial",
               "Deixe um único canonical por página.", url, " e ".join(canonicos[:3]))
        elif canonicos:
            c = canonicos[0]
            if eh_raiz(c) and not eh_raiz(final):
                an("canonical-home", "critico", "Página interna diz que o endereço oficial dela é a home",
                   "Aponte o canonical para a própria página. Do jeito atual, o Google pode deixá-la fora da busca.",
                   url, "canonical: " + c)
            elif chave_sem_barra(c) != chave_sem_barra(final) and not urllib.parse.urlsplit(final).query:
                an("canonical-diferente", "importante", "O endereço oficial declarado é outro",
                   "Se a página tem conteúdo próprio, aponte o canonical para ela mesma. Se é outra forma do mesmo endereço, use no sitemap e nos links só a forma oficial.",
                   url, "canonical: " + c)
        elif not noindex:
            an("canonical-ausente", "melhoria", "Página sem endereço oficial (canonical)",
               "Declare o próprio endereço. Ajuda quando a página abre com parâmetros de campanha.", url)

        # texto
        if not noindex:
            if not titulo:
                an("titulo-ausente", "importante", "Página sem título",
                   "Escreva um título com o assunto da página e as palavras da busca.", url)
            elif len(titulo) > 70:
                an("titulo-longo", "melhoria", "Título longo, que pode aparecer cortado",
                   "Coloque o essencial no começo. Não há limite oficial; cerca de 60 caracteres costuma caber.",
                   url, "%d caracteres: %s" % (len(titulo), titulo))
            partes = [simplificar(x) for x in re.split(r"\s+[|/–—-]\s+", titulo)]
            if any(x and partes.count(x) > 1 for x in partes):
                an("titulo-nome-repetido", "melhoria", "Título repete o mesmo nome",
                   "A plataforma pode estar somando o nome da loja a um título que já o tem. Deixe em um lugar só.",
                   url, titulo)
            if not descricao:
                an("descricao-ausente", "melhoria", "Página sem descrição",
                   "Escreva um resumo honesto que dê motivo para clicar. O Google pode usar outro trecho.", url)
            if not any(doc.h1):
                an("h1-ausente", "melhoria", "Página sem título principal (H1) no HTML",
                   "Use um H1 que diga o assunto da página.", url)
            if palavras < 60 and doc.scripts:
                an("pouco-texto", "critico" if inicial and palavras < 15 else "importante",
                   "O HTML chega quase sem texto",
                   "Se o conteúdo só aparece com JavaScript, entregue o texto já no HTML (renderização no servidor ou páginas prontas). O Google costuma executar JavaScript; outros robôs podem não executar.",
                   url, "%d palavras no HTML inicial" % palavras)
            if not doc.idioma:
                an("idioma-ausente", "melhoria", "A página não declara o idioma",
                   "Acrescente lang na tag html, por exemplo pt-BR.", url)
            if "viewport" not in [n for n, _ in doc.metas]:
                an("viewport-ausente", "importante", "A página não está preparada para celular",
                   "Acrescente a meta viewport e confira o layout no celular.", url)
            if doc.imagens_sem_alt:
                an("imagem-sem-alt", "melhoria", "Imagens sem texto alternativo",
                   "Descreva as imagens que informam algo; nas decorativas, use alt vazio.",
                   url, "%d de %d imagens" % (doc.imagens_sem_alt, doc.imagens))
        self.ver_dados_estruturados(url, doc, visivel, reg)

    def ver_dados_estruturados(self, url, doc, visivel, reg):
        achatado = " %s " % simplificar(visivel)
        encontrados, no_ar, sumidos = [], 0, []
        # Procuro nas duas formas: juntar pedaços não pode esconder um preço que já estava inteiro.
        com_precos = visivel + " | " + precos_unidos(visivel)
        for bruto in doc.jsonld:
            try:
                dado = json.loads(bruto)
            except (ValueError, RecursionError) as e:
                self.anotar("jsonld-invalido", "importante", "Dados estruturados com erro de escrita",
                            "Corrija o JSON. Com erro, o Google ignora o bloco inteiro.", url, e)
                continue
            for obj in objetos(dado):
                ts = tipos(obj)
                encontrados += ts
                if "Question" in ts and obj.get("name"):
                    if " %s " % simplificar(obj["name"]) not in achatado:
                        self.anotar("faq-fora-da-tela", "nao_verificado",
                                    "Não achei no HTML uma pergunta dos dados estruturados",
                                    "Abra a página no navegador e procure a pergunta. Se ela não estiver lá, mostre-a ou tire-a dos dados: "
                                    "o conteúdo marcado precisa ser visível.",
                                    url, obj["name"])
                if "Offer" in ts and re.match(r"^\d+([.,]\d+)?$", str(obj.get("price", ""))):
                    valor = float(str(obj["price"]).replace(",", "."))
                    inteiro = "{:,.2f}".format(valor)
                    formas = {inteiro, inteiro.replace(",", ""), "%.2f" % valor}
                    formas |= {f.replace(",", "#").replace(".", ",").replace("#", ".") for f in formas}
                    if valor == int(valor):
                        formas |= {str(int(valor)), "{:,}".format(int(valor)).replace(",", ".")}
                    if any(re.search(r"(?<![\d.,])%s(?!\d)" % re.escape(f), com_precos) for f in formas):
                        no_ar += 1
                    elif valor:
                        sumidos.append(str(obj["price"]))
                if "AggregateRating" in ts:
                    self.anotar("nota-declarada", "info", "A página declara nota de avaliação",
                                "Confirme que as avaliações são reais e aparecem na página.", url,
                                "nota %s" % obj.get("ratingValue", "?"))
        # Produto com cor ou tamanho declara um preço por opção e mostra só "a partir de".
        # Se algum preço bate, os outros podem ser variações: é dúvida, não defeito.
        for preco in dict.fromkeys(sumidos):
            if no_ar:
                self.anotar("preco-de-variacao", "nao_verificado", "Não achei no HTML um dos preços declarados",
                            "Se o produto tem opções, escolha cada uma no navegador e veja se o preço muda para o declarado. "
                            "Se não tem, confira qual preço está certo.", url, "Preço declarado: %s" % preco)
            else:
                self.anotar("preco-fora-da-tela", "nao_verificado",
                            "Não achei no HTML o preço dos dados estruturados",
                            "Abra a página no navegador e compare plano, período e valor antes de mudar qualquer coisa. "
                            "Se forem mesmo diferentes, use a mesma fonte para os dois.", url,
                            "Preço declarado: %s" % preco)
        reg["tipos"] = sorted(set(encontrados))

    # -- links, robôs e llms.txt

    def ver_links(self):
        vistos = {chave(p["url"]) for p in self.paginas} | {chave(p["final"]) for p in self.paginas if p.get("final")}
        faltam = [(a, o) for k, (a, o) in self.links.items() if k not in vistos and permitido(self.grupos, "*", a)]
        amostra = faltam[: self.args.links]
        if amostra:
            self.dizer("Conferindo %d links internos…" % len(amostra))
        quebrados = sem_resposta = tentados = 0
        for alvo, origem in amostra:
            if self.nav.parou:
                break
            tentados += 1
            r = self.nav.buscar(alvo, limite=2048)
            if r.status in (404, 410) and not r.erro:
                quebrados += 1
                self.anotar("link-quebrado", "importante", "Link interno leva a página que não existe",
                            "Corrija o link ou redirecione o endereço antigo.", origem, "Link para " + alvo)
            elif r.erro or r.barrada or r.saiu_do_site or r.status >= 400:
                sem_resposta += 1
                motivo = r.erro or ("redireciona para outro domínio" if r.saiu_do_site else "HTTP %d" % r.status)
                self.anotar("link-nao-conferido", "nao_verificado", "Não consegui conferir alguns links internos",
                            "Abra o link no navegador. Pode ser proteção contra robôs, falha momentânea ou erro do servidor.",
                            origem, "Link para %s: %s" % (alvo, motivo))
        # Tentar não é conferir: quem lê precisa saber quantos ficaram sem resposta.
        self.links_internos = {
            "encontrados": len(faltam),
            "conferidos": tentados - sem_resposta,
            "quebrados": quebrados,
            "sem_resposta": sem_resposta,
            "nao_testados": len(faltam) - tentados,
        }

    def ver_acesso_dos_robos(self):
        self.dizer("Testando a página inicial com a identificação dos robôs…")
        for nome, funcao, _ in ROBOS:
            if funcao != "busca" or self.robos[nome] is False:
                continue
            if self.nav.parou:
                break
            r = self.nav.buscar(self.raiz, agente="Mozilla/5.0 (compatible; %s/1.0)" % nome)
            barrado = bool(r.erro or r.barrada or r.status >= 400)
            self.robos_simulados[nome] = not barrado
            if barrado:
                self.anotar("robo-barrado-no-servidor", "importante", "O servidor pode estar barrando robôs de busca",
                            "Confira o firewall e os registros do servidor. O teste só imita o nome do robô: o verdadeiro pode passar.",
                            self.raiz, "%s: %s" % (nome, r.erro or "HTTP %d" % r.status))

    def ver_llms(self):
        r = self.nav.buscar(self.raiz + "llms.txt", limite=65536)
        if r.erro or r.barrada or r.status >= 500:
            situacao = "não consegui verificar"
        else:
            situacao = "existe" if r.status == 200 and not r.eh_html else "não existe"
        self.anotar("llms", "info", "llms.txt: " + situacao,
                    "O Google diz que ignora esse arquivo. Não encontramos prova de que ele traga citações; é opcional, mas barato e útil para reunir os fatos do site.",
                    self.raiz + "llms.txt")

    def resultado(self):
        if self.nav.parou:
            self.anotar("coleta-interrompida", "nao_verificado", "Parei a leitura antes do fim",
                        "O resultado cobre só o que foi lido até aqui. Não rode de novo em seguida: espere algumas horas, "
                        "use menos páginas ou peça ao dono do site. Isto não prova que o Google recebe o mesmo bloqueio.",
                        self.nav.parou_em, self.nav.parou)
        achados = sorted(self.achados.values(), key=lambda a: (NIVEIS.index(a["nivel"]), -len(a["casos"])))
        return {
            "versao": VERSAO,
            "data": datetime.datetime.now().astimezone().isoformat(timespec="minutes"),
            "site": self.raiz,
            "pedidos": self.nav.pedidos,
            "interrompida": self.nav.parou,
            "interrompida_em": self.nav.parou_em,
            "sitemap": self.sitemap,
            "links_internos": self.links_internos,
            "robos": self.robos,
            "robos_simulados": self.robos_simulados,
            "paginas": self.paginas,
            "achados": achados,
        }


# ---------------------------------------------------------------- relatório


def frase_dos_links(li, lidas, parou):
    if parou and not li["encontrados"]:
        # Sem ler as páginas não se sabe se há links: é diferente de não haver.
        return "Links internos: a leitura parou antes de analisá-los; quantidade desconhecida."
    if not lidas:
        return "Links internos: não analisados, porque nenhuma página da amostra foi lida."
    if parou:
        return "Links internos, só das %d página(s) lida(s) antes da parada: %d encontrados, %d conferidos (%d quebrados), %d sem resposta, %d não testados." % (
            lidas, li["encontrados"], li["conferidos"], li["quebrados"], li["sem_resposta"], li["nao_testados"])
    if not li["encontrados"]:
        return "Fora dessas páginas, não havia outros links internos para conferir."
    return "Outros links internos: %d encontrados, %d conferidos (%d quebrados), %d sem resposta, %d não testados." % (
        li["encontrados"], li["conferidos"], li["quebrados"], li["sem_resposta"], li["nao_testados"])


def relatorio(res, max_casos=5):
    lidas = [p for p in res["paginas"] if not p.get("nao_lida")]
    s = ["# Verificação técnica: %s" % res["site"], ""]
    total = res["sitemap"]["urls"]
    # A inicial e os links podem estar fora do sitemap: misturar as contas daria "4 de 3".
    do_mapa = sum(bool(p.get("no_sitemap")) for p in lidas)
    if not total:
        cobertura = " (sem sitemap lido)"
    else:
        cobertura = " (%d de %s%d no sitemap, %d fora dele%s)" % (
            do_mapa, "pelo menos " if res["sitemap"].get("nao_lidos") else "", total, len(lidas) - do_mapa,
            "; li só parte dos sitemaps" if res["sitemap"].get("nao_lidos") else "")
    cobertura += ". Pedidos ao site: %d" % res["pedidos"]
    s.append("Data: %s. Páginas lidas: %d%s. %s" % (
        res["data"], len(lidas), cobertura,
        frase_dos_links(res["links_internos"], len(lidas), res.get("interrompida"))))
    s.append("")
    conta = {n: sum(a["nivel"] == n for a in res["achados"]) for n in NIVEIS}
    s.append("**%d crítico(s), %d importante(s), %d melhoria(s).** É uma amostra: zero problema aqui não quer dizer que o site inteiro está certo."
             % (conta["critico"], conta["importante"], conta["melhoria"]))
    for nivel in NIVEIS:
        grupo = [a for a in res["achados"] if a["nivel"] == nivel]
        if not grupo:
            continue
        s += ["", "## " + NOME_NIVEL[nivel], ""]
        for a in grupo:
            s.append("### %s" % a["titulo"])
            s.append("Como resolver: " + a["correcao"])
            for c in a["casos"][:max_casos]:
                if c["onde"] or c["prova"]:
                    s.append("- " + " — ".join(x for x in ("`%s`" % c["onde"] if c["onde"] else "", c["prova"]) if x))
            if len(a["casos"]) > max_casos:
                s.append("- e mais %d caso(s)" % (len(a["casos"]) - max_casos))
            s.append("")
    simulados = res["robos_simulados"]
    s += ["## O que o robots.txt permite", "",
          "| Robô | Para que serve | Permissão |" + (" Resposta ao nome do robô |" if simulados else ""),
          "| --- | --- | --- |" + (" --- |" if simulados else "")]
    for nome, funcao, uso in ROBOS:
        livre = res["robos"].get(nome)
        linha = "| %s | %s | %s |" % (nome, uso, "não sei" if livre is None else "permitido" if livre else
                "bloqueado" + (" (escolha sua; não é erro)" if funcao == "treino" else ""))
        if simulados:
            linha += " %s |" % {True: "abriu", False: "barrado"}.get(simulados.get(nome), "não testado")
        s.append(linha)
    s += ["", "Isto mostra permissão para a página inicial, não visita. Só o Search Console e os registros do servidor confirmam que o robô "
          "verdadeiro leu a página, e nada aqui indica posição ou citação em IA."]
    if simulados:
        s.append("A última coluna é um teste que só imita o nome do robô.")
    s += ["", "## Páginas lidas", "", "| Página | Status | Título | Palavras no HTML | Dados estruturados |",
          "| --- | --- | --- | --- | --- |"]
    for p in res["paginas"]:
        s.append("| %s | %s | %s | %s | %s |" % (limpar(p["url"], 110), p["status"] or "erro", p.get("titulo", ""),
                 p.get("palavras", ""), limpar(", ".join(p.get("tipos", [])), 90)))
    return "\n".join(s) + "\n"


def comparar(antes, depois):
    def casos(res):
        return {(a["id"], c["onde"]): (a["titulo"], a["nivel"]) for a in res["achados"]
                if a["nivel"] in ("critico", "importante", "melhoria") for c in a["casos"]}

    a, d = casos(antes), casos(depois)
    lidas = {p["url"] for p in depois["paginas"] if not p.get("nao_lida")}
    de_pagina = {p["url"] for p in antes["paginas"]}
    # Só é "resolvido" o que foi relido agora; o resto fica sem resposta.
    sumiu = [k for k in a if k not in d]
    # Coleta interrompida não releu robots, sitemap e afins: o sumiço não prova conserto.
    parou = depois.get("interrompida")
    sem_releitura = [k for k in sumiu if k[1] not in lidas and (parou or k[1] in de_pagina)]
    resolvidos = [k for k in sumiu if k not in sem_releitura]
    s = ["# Antes e depois: %s" % depois["site"], "", "De %s para %s." % (antes["data"], depois["data"]), ""]
    for titulo, lista, fonte in (("Resolvido", resolvidos, a), ("Continua", [k for k in a if k in d], d),
                                 ("Novo", [k for k in d if k not in a], d),
                                 ("Sem releitura nesta rodada", sem_releitura, a)):
        s.append("## %s (%d)" % (titulo, len(lista)))
        s += ["- %s: %s%s" % (NOME_NIVEL[fonte[k][1]], fonte[k][0], " — `%s`" % k[1] if k[1] else "") for k in lista[:40]]
        if len(lista) > 40:
            s.append("- e mais %d" % (len(lista) - 40))
        s.append("")
    s.append("Isto compara só a parte técnica. Cliques, posição e citações precisam ser lidos nas ferramentas de busca.")
    return "\n".join(s) + "\n"


def principal():
    for fluxo in (sys.stdout, sys.stderr):  # o terminal do Windows nem sempre usa UTF-8
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Verifica a base técnica de SEO e GEO de um site.")
    ap.add_argument("site", help="endereço do site, ex.: https://seusite.com.br")
    ap.add_argument("--paginas", type=int, default=15, help="quantas páginas ler (padrão 15, máximo 200)")
    ap.add_argument("--pagina", action="append", help="inclui esta página na leitura; pode repetir")
    ap.add_argument("--links", type=int, default=25, help="quantos links internos conferir (padrão 25)")
    ap.add_argument("--pausa", type=float, default=0.3, help="segundos entre pedidos (padrão 0.3)")
    ap.add_argument("--testar-robos", action="store_true",
                    help="abre a página inicial com o nome dos robôs de busca; use só no seu próprio site")
    ap.add_argument("--salvar", metavar="ARQUIVO", help="grava o resultado em JSON, para comparar depois")
    ap.add_argument("--comparar", metavar="ARQUIVO", help="compara com um JSON gravado antes")
    ap.add_argument("--json", action="store_true", help="mostra JSON em vez do relatório")
    ap.add_argument("--falhar", action="store_true", help="termina com erro se houver item crítico (para CI)")
    args = ap.parse_args()
    args.paginas = min(max(args.paginas, 1), 200)
    args.links = min(max(args.links, 0), 300)
    args.pausa = max(args.pausa, 0)
    site = args.site if re.match(r"^https?://", args.site, re.I) else "https://" + args.site
    if not urllib.parse.urlsplit(site).hostname:
        ap.error("endereço inválido: %s" % args.site)

    antes = None
    if args.comparar:
        try:
            with open(args.comparar, encoding="utf-8") as f:
                antes = json.load(f)
        except (OSError, ValueError) as e:
            ap.error("não consegui abrir %s: %s" % (args.comparar, e))
        if host_base(antes.get("site", "http://x")) != host_base(site):
            ap.error("o arquivo de comparação é de outro site: %s" % antes.get("site"))
        # Relê as mesmas páginas; senão a comparação misturaria amostras diferentes.
        args.pagina = (args.pagina or []) + [p["url"] for p in antes["paginas"]]

    res = Analise(site, args).rodar()
    if args.salvar:
        with open(args.salvar, "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=2)
        Analise.dizer("Resultado gravado em " + args.salvar)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    elif antes:
        print(comparar(antes, res))
    else:
        print(relatorio(res))
    if args.falhar and any(a["nivel"] == "critico" for a in res["achados"]):
        raise SystemExit(1)


if __name__ == "__main__":
    principal()
