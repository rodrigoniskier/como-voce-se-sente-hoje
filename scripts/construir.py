#!/usr/bin/env python3
"""Monta o livro "Como você se sente hoje?" a partir dos arquivos Markdown.

Uso:
    python3 scripts/construir.py                 # todos os capítulos listados em livro.yml
    python3 scripts/construir.py --cap 1         # só o capítulo 1
    python3 scripts/construir.py --cap 1 --amostra 5   # capítulo 1, só os 5 primeiros dias
    python3 scripts/construir.py --sem-ebook     # pula o EPUB

Saídas (em saida/):
    impresso/<nome>.pdf   PDF interior para a KDP (5,5 x 8,5 pol., sem sangria)
    ebook/<nome>.epub     eBook (EPUB 3), se o pandoc estiver instalado
    html/<nome>.html      HTML intermediário, útil para conferir

Dependências: python3 -m pip install weasyprint markdown pyyaml ; pandoc (para o EPUB).
"""
import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

import markdown
import yaml

RAIZ = Path(__file__).resolve().parent.parent
LIVRO = RAIZ / "livro"
LAYOUT = RAIZ / "layout"
SAIDA = RAIZ / "saida"

SEMANA_EXTENSO = {1: "Primeira semana", 2: "Segunda semana", 3: "Terceira semana",
                  4: "Quarta semana", 5: "Para terminar"}


# ---------------------------------------------------------------- texto

def senhor(texto_html: str) -> str:
    """SENHOR (o nome de Deus na ARA) em versalete, como nas Bíblias impressas."""
    return re.sub(r"\bSENHOR\b", '<span class="nome-divino">Senhor</span>', texto_html)


def md_para_html(texto: str) -> str:
    # blocos ::: cuidado ... :::
    def bloco(m):
        corpo = markdown.markdown(m.group(2).strip(), extensions=["extra", "smarty"])
        return (f'\n<aside class="{m.group(1)}"><p class="rotulo-cuidado">Um cuidado</p>'
                f"{corpo}</aside>\n")
    texto = re.sub(r"^::: *(\w+)\s*\n(.*?)\n:::\s*$", bloco, texto, flags=re.S | re.M)
    h = markdown.markdown(texto, extensions=["extra", "smarty"],
                          extension_configs={"smarty": {"smart_quotes": False}})
    return senhor(h)


def capitular(h: str) -> str:
    """Põe a primeira letra do primeiro parágrafo numa capitular (letra grande)."""
    return re.sub(r"^<p>([“\"'‘]?)(\w)", r'<p class="com-capitular"><span class="capitular">\1\2</span>', h, count=1)


def ler_dia(caminho: Path) -> dict:
    bruto = caminho.read_text(encoding="utf-8")
    _, cab, corpo = bruto.split("---", 2)
    meta = yaml.safe_load(cab)
    secoes = {}
    for parte in re.split(r"^## ", corpo.strip(), flags=re.M):
        if not parte.strip():
            continue
        titulo, _, conteudo = parte.partition("\n")
        secoes[titulo.strip()] = conteudo.strip()
    meta["secoes"] = secoes
    meta["arquivo"] = caminho.name
    return meta


# ---------------------------------------------------------------- HTML de cada parte

def html_texto_biblico(dia: dict) -> str:
    trechos = [t.strip() for t in re.split(r"\s*\[\.\.\.\]\s*", dia["texto"].strip()) if t.strip()]
    paragrafos = '<p class="omissao">· · ·</p>'.join(
        f"<p>{senhor(html.escape(t, quote=False))}</p>" for t in trechos)
    ref = html.escape(dia["referencia"])
    leia = ""
    if dia.get("leia_tambem"):
        leia = f'<p class="leia-tambem">{senhor(html.escape(dia["leia_tambem"], quote=False))}</p>'
    return (f'<blockquote class="texto-do-dia">{paragrafos}'
            f'<p class="referencia">{ref} <span class="versao">{html.escape(dia["versao"])}</span></p>'
            f"</blockquote>{leia}")


ORDEM = [("Meditação", "meditacao"), ("Oração", "oracao"),
         ("Para praticar hoje", "pratica"), ("Para o pequeno grupo", "grupo"),
         ("Para se aprofundar", "aprofundar")]


def html_dia(dia: dict, semana_titulo: str) -> str:
    partes = [f'<section class="dia" id="dia-{dia["dia"]:02d}">',
              f'<p class="sobretitulo">{html.escape(semana_titulo)}</p>',
              f'<p class="numero-dia"><span>Dia</span> {dia["dia"]}</p>',
              f'<h2 class="titulo-dia">{html.escape(dia["titulo"])}</h2>',
              html_texto_biblico(dia)]
    for nome, classe in ORDEM:
        if nome not in dia["secoes"]:
            continue
        corpo = md_para_html(dia["secoes"][nome])
        if classe == "meditacao":
            corpo = capitular(corpo)
        partes.append(f'<div class="secao {classe}"><h3>{nome}</h3>{corpo}</div>')
    partes.append("</section>")
    return "\n".join(partes)


def html_anotacoes(semana: dict) -> str:
    return f"""
<section class="anotacoes">
  <p class="sobretitulo">{html.escape(SEMANA_EXTENSO.get(semana['numero'], ''))} · {html.escape(semana['titulo'])}</p>
  <h2>Suas anotações</h2>
  <p class="pergunta">O que Deus me mostrou nestes dias?</p>
  <div class="linhas">{"<div></div>" * 8}</div>
  <p class="pergunta">Um pedido que eu entrego a Ele:</p>
  <div class="linhas">{"<div></div>" * 5}</div>
</section>"""


def html_capitulo(pasta: Path, amostra: int | None) -> tuple[str, list]:
    cap = yaml.safe_load((pasta / "capitulo.yml").read_text(encoding="utf-8"))
    dias = [ler_dia(p) for p in sorted(pasta.glob("dia*.md"))]
    if amostra:
        dias = dias[:amostra]
    abertura = md_para_html((pasta / "00-abertura.md").read_text(encoding="utf-8"))
    out = [f"""
<section class="abertura-capitulo" id="cap-{cap['numero']:02d}">
  <p class="cap-numero">Capítulo {cap['numero']}</p>
  <div class="cap-ornamento">❦</div>
  <h1 class="cap-titulo">{html.escape(cap['titulo'])}</h1>
</section>
<section class="intro-capitulo">{capitular(abertura)}</section>"""]
    semanas = {s["numero"]: s for s in cap["semanas"]}
    sumario = []
    atual = None
    for dia in dias:
        s = semanas[dia["semana"]]
        if dia["semana"] != atual:
            if atual is not None:
                out.append(html_anotacoes(semanas[atual]))
            atual = dia["semana"]
            out.append(f"""
<section class="abertura-semana" id="semana-{cap['numero']:02d}-{s['numero']}">
  <p class="sem-rotulo">{html.escape(SEMANA_EXTENSO.get(s['numero'], ''))}</p>
  <h2 class="sem-titulo">{html.escape(s['titulo'])}</h2>
  <p class="sem-dias">{html.escape(s['dias'])}</p>
  <p class="sem-resumo">{html.escape(s['resumo'])}</p>
</section>""")
            sumario.append(("semana", s))
        out.append(html_dia(dia, f"{s['titulo']}"))
        sumario.append(("dia", dia))
    if atual is not None:
        out.append(html_anotacoes(semanas[atual]))
    return "\n".join(out), [(cap, sumario)]


def html_sumario(itens) -> str:
    linhas = []
    for cap, lista in itens:
        linhas.append(f'<li class="s-cap"><a href="#cap-{cap["numero"]:02d}">'
                      f'Capítulo {cap["numero"]} · {html.escape(cap["titulo"])}</a></li>')
        for tipo, x in lista:
            if tipo == "semana":
                linhas.append(f'<li class="s-sem">{html.escape(x["titulo"])}</li>')
            else:
                linhas.append(f'<li class="s-dia"><a href="#dia-{x["dia"]:02d}">'
                              f'<span class="s-n">{x["dia"]}</span> {html.escape(x["titulo"])}'
                              f'<span class="s-ref"> · {html.escape(x["referencia"])}</span></a></li>')
    return f'<section class="sumario"><h2>Sumário</h2><ul>{"".join(linhas)}</ul></section>'


def html_livro(lingua: str, caps: list[str], amostra: int | None) -> tuple[str, dict]:
    base = LIVRO / lingua
    meta = yaml.safe_load((base / "livro.yml").read_text(encoding="utf-8"))
    corpo, itens = [], []
    for nome in caps:
        h, s = html_capitulo(base / nome, amostra)
        corpo.append(h)
        itens += s
    como_usar = md_para_html((base / "00-como-usar.md").read_text(encoding="utf-8"))
    v = meta["versao_biblica"]
    t = html.escape(meta["titulo"])
    pre = f"""
<section class="falsa-folha-de-rosto"><p>{t}</p></section>
<section class="folha-de-rosto">
  <h1>{t}</h1>
  <p class="subtitulo">{html.escape(meta['subtitulo'])}</p>
  <div class="ornamento">❦</div>
  <p class="autor">{html.escape(meta['autor'])}</p>
</section>
<section class="creditos">
  <p>{t}<br>{html.escape(meta['subtitulo'])}</p>
  <p>Copyright © {html.escape(str(meta['ano']))} {html.escape(meta['autor'])}. Todos os direitos reservados.
  Nenhuma parte deste livro pode ser reproduzida sem autorização do autor, exceto em citações breves.</p>
  <p>{html.escape(v['credito'])}</p>
  <p>Este livro não substitui acompanhamento médico ou psicológico.</p>
  <p>{html.escape(meta['edicao'])}, {html.escape(str(meta['ano']))}<br>ISBN {html.escape(meta['isbn_impresso'])}</p>
</section>
<section class="como-usar"><h2>Como usar este livro</h2>{como_usar}</section>
{html_sumario(itens)}"""
    doc = f"""<!DOCTYPE html>
<html lang="{meta['idioma']}"><head><meta charset="utf-8"><title>{t}</title></head>
<body><div class="livro">{pre}{''.join(corpo)}</div></body></html>"""
    return doc, meta


# ---------------------------------------------------------------- saídas

def gerar_pdf(doc: str, destino: Path):
    from weasyprint import HTML, CSS
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()
    css = CSS(filename=str(LAYOUT / "impresso.css"), font_config=fc)
    pdf = HTML(string=doc, base_url=str(LAYOUT)).render(stylesheets=[css], font_config=fc)
    pdf.write_pdf(str(destino))
    return len(pdf.pages)


def gerar_epub(doc: str, meta: dict, destino: Path, html_tmp: Path):
    if not shutil.which("pandoc"):
        print("pandoc não encontrado: EPUB não gerado")
        return
    cmd = ["pandoc", str(html_tmp), "-f", "html", "-t", "epub3", "-o", str(destino),
           "--css", str(LAYOUT / "ebook.css"), "--toc", "--toc-depth=2",
           "--metadata", f"title={meta['titulo']}", "--metadata", f"subtitle={meta['subtitulo']}",
           "--metadata", f"author={meta['autor']}", "--metadata", f"lang={meta['idioma']}",
           "--split-level=2"]
    for f in sorted((LAYOUT / "fontes").glob("EBGaramond-*.ttf")):
        cmd += ["--epub-embed-font", str(f)]
    subprocess.run(cmd, check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lingua", default="pt")
    ap.add_argument("--cap", type=int, help="número do capítulo (padrão: todos)")
    ap.add_argument("--amostra", type=int, help="só os N primeiros dias de cada capítulo")
    ap.add_argument("--sem-ebook", action="store_true")
    ap.add_argument("--nome", help="nome do arquivo de saída, sem extensão")
    a = ap.parse_args()

    meta = yaml.safe_load((LIVRO / a.lingua / "livro.yml").read_text(encoding="utf-8"))
    caps = meta["capitulos"]
    if a.cap:
        caps = [c for c in caps if c.startswith(f"cap{a.cap:02d}")]
        if not caps:
            sys.exit(f"capítulo {a.cap} não está em livro.yml")
    nome = a.nome or (f"{a.lingua}-" + ("-".join(caps) if a.cap else "livro-completo")
                      + (f"-amostra{a.amostra}" if a.amostra else ""))

    doc, meta = html_livro(a.lingua, caps, a.amostra)
    for sub in ("impresso", "ebook", "html"):
        (SAIDA / sub).mkdir(parents=True, exist_ok=True)
    html_tmp = SAIDA / "html" / f"{nome}.html"
    html_tmp.write_text(doc, encoding="utf-8")
    paginas = gerar_pdf(doc, SAIDA / "impresso" / f"{nome}.pdf")
    print(f"PDF: saida/impresso/{nome}.pdf ({paginas} páginas)")
    if not a.sem_ebook:
        gerar_epub(doc, meta, SAIDA / "ebook" / f"{nome}.epub", html_tmp)
        print(f"EPUB: saida/ebook/{nome}.epub")


if __name__ == "__main__":
    main()
