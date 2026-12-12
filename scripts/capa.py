#!/usr/bin/env python3
"""Gera as opções de capa do volume: frente do eBook (1600 x 2560 px) e capa inteira
do impresso para a KDP (frente, lombada e contracapa, com sangria de 0,125 pol.).

Só tipografia e desenhos vetoriais feitos aqui: nenhuma imagem de terceiros.

Uso: python3 scripts/capa.py --volume 1 --paginas 304 [--papel creme|branco]
"""
import argparse, math, subprocess, yaml
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTES = RAIZ / "layout" / "fontes"
SAIDA = RAIZ / "capa"
ESPESSURA = {"creme": 0.0025, "branco": 0.002252}   # polegadas por página (KDP, miolo P&B)
L, A, S = 5.5, 8.5, 0.125                             # largura, altura do livro e sangria

FONT_CSS = "".join(
    f'@font-face {{ font-family: "{fam}"; src: url({FONTES / arq}); font-weight: {p}; {"font-style: italic;" if "Italic" in arq else ""} }}\n'
    for fam, arq, p in [("EB Garamond", "EBGaramond-400.ttf", 400), ("EB Garamond", "EBGaramond-500.ttf", 500),
                        ("EB Garamond", "EBGaramond-600.ttf", 600), ("EB Garamond", "EBGaramond-Italic-400.ttf", 400),
                        ("Josefin Sans", "JosefinSans-400.ttf", 400), ("Josefin Sans", "JosefinSans-600.ttf", 600)])

# ---------------------------------------------------------------- desenhos

def ramo_oliveira(cor: str) -> str:
    """Ramo de oliveira em traço simples (desenho próprio)."""
    folhas = []
    def ponto(t):  # curva do galho
        x0, y0, cx, cy, x1, y1 = 20, 280, 120, 150, 260, 40
        x = (1-t)**2*x0 + 2*(1-t)*t*cx + t**2*x1
        y = (1-t)**2*y0 + 2*(1-t)*t*cy + t**2*y1
        dx = 2*(1-t)*(cx-x0) + 2*t*(x1-cx); dy = 2*(1-t)*(cy-y0) + 2*t*(y1-cy)
        return x, y, math.degrees(math.atan2(dy, dx))
    for i, t in enumerate([0.12, 0.22, 0.32, 0.42, 0.52, 0.62, 0.72, 0.82, 0.92]):
        x, y, ang = ponto(t)
        lado = 1 if i % 2 == 0 else -1
        tam = 34 - i * 1.6
        folhas.append(f'<ellipse cx="{x + lado*0}" cy="{y}" rx="{tam}" ry="{tam*0.32:.1f}" '
                      f'transform="rotate({ang + lado*42:.1f} {x:.1f} {y:.1f}) translate({tam*0.9:.1f} 0)" '
                      f'fill="none" stroke="{cor}" stroke-width="2.2"/>')
    x, y, ang = ponto(1.0)
    folhas.append(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="7" transform="rotate({ang:.1f} {x} {y}) translate(16 0)" fill="none" stroke="{cor}" stroke-width="2.2"/>')
    for t, lado in [(0.37, 1), (0.67, -1)]:
        x, y, ang = ponto(t)
        folhas.append(f'<circle cx="{x + lado*14:.1f}" cy="{y + 18:.1f}" r="7" fill="{cor}" opacity=".85"/>')
    return (f'<svg viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="M20 280 Q120 150 260 40" fill="none" stroke="{cor}" stroke-width="2.6" stroke-linecap="round"/>'
            + "".join(folhas) + "</svg>")


def sol_nascente() -> str:
    raios = "".join(
        f'<line x1="{150 + 70*math.cos(math.radians(a)):.1f}" y1="{200 - 70*math.sin(math.radians(a)):.1f}" '
        f'x2="{150 + 118*math.cos(math.radians(a)):.1f}" y2="{200 - 118*math.sin(math.radians(a)):.1f}" '
        f'stroke="#f7e3c4" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>'
        for a in range(15, 166, 15))
    return ('<svg viewBox="0 0 300 210" xmlns="http://www.w3.org/2000/svg">'
            f'{raios}<path d="M95 200 A55 55 0 0 1 205 200 Z" fill="#fbe3bf"/>'
            '<line x1="10" y1="200.5" x2="290" y2="200.5" stroke="#f7e3c4" stroke-width="1.4"/></svg>')


def janela() -> str:
    return ('<svg viewBox="0 0 200 300" xmlns="http://www.w3.org/2000/svg">'
            '<ellipse cx="100" cy="170" rx="96" ry="130" fill="#f3c784" opacity=".06"/>'
            '<ellipse cx="100" cy="170" rx="74" ry="112" fill="#f3c784" opacity=".07"/>'
            '<path d="M55 270 V120 A45 45 0 0 1 145 120 V270 Z" fill="#f2c07a"/>'
            '<path d="M60 268 V122 A40 40 0 0 1 140 122 V268 Z" fill="#f7d79f" opacity=".7"/>'
            '<path d="M55 270 V120 A45 45 0 0 1 145 120 V270 Z" fill="none" stroke="#f6dcae" stroke-width="3"/>'
            '<line x1="100" y1="76" x2="100" y2="270" stroke="#c7814a" stroke-width="3"/>'
            '<line x1="55" y1="170" x2="145" y2="170" stroke="#c7814a" stroke-width="3"/>'
            '<line x1="40" y1="272" x2="160" y2="272" stroke="#f6dcae" stroke-width="3" stroke-linecap="round"/></svg>')

# ---------------------------------------------------------------- fundos (gerados aqui, sem faixas)

def _hex(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))

def _mistura(paradas, t):
    for (p0, c0), (p1, c1) in zip(paradas, paradas[1:]):
        if t <= p1:
            u = (t - p0) / (p1 - p0) if p1 > p0 else 0
            u = u * u * (3 - 2 * u)
            return tuple(a + (b - a) * u for a, b in zip(_hex(c0), _hex(c1)))
    return _hex(paradas[-1][1])

def fundo_png(tipo, w_in, h_in, nome, cx_in=None, dpi=200):
    """Gera um fundo em degradê suave (PNG) e devolve o caminho."""
    from PIL import Image
    import random
    W, H = int(w_in * dpi), int(h_in * dpi)
    img = Image.new("RGB", (W, H))
    px = img.load()
    rnd = random.Random(7)
    if tipo == "aurora":
        par = [(0, "#2b3757"), (.30, "#474d74"), (.52, "#76698a"), (.76, "#c3907d"), (1, "#f0c79c")]
        linhas = [_mistura(par, y / (H - 1)) for y in range(H)]
        for y in range(H):
            r, g, b = linhas[y]
            for x in range(W):
                d = rnd.random() - .5          # leve ruído para evitar faixas na impressão
                px[x, y] = (int(r + d), int(g + d), int(b + d))
    else:  # noite com halo em volta da janela
        cx = (cx_in if cx_in is not None else w_in / 2) * dpi
        cy, rx, ry = h_in * .62 * dpi, w_in * .7 * dpi, h_in * .55 * dpi
        par = [(0, "#36435e"), (.55, "#243047"), (1, "#1a2233")]
        for y in range(H):
            for x in range(W):
                t = min(1, math.hypot((x - cx) / rx, (y - cy) / ry))
                r, g, b = _mistura(par, t)
                d = rnd.random() - .5
                px[x, y] = (int(r + d), int(g + d), int(b + d))
    caminho = SAIDA / "fundos" / nome
    caminho.parent.mkdir(parents=True, exist_ok=True)
    img.save(caminho)
    return caminho

# ---------------------------------------------------------------- opções

OPCOES = {
    "a": dict(nome="Aurora", fundo="aurora",
              tinta="#fbf3e6", suave="#f3dcc0", detalhe="#f6d3a2", arte=sol_nascente, arte_pos="bottom"),
    "b": dict(nome="Bálsamo", fundo="#f2ecdf", tinta="#2c2e26", suave="#5c6449", detalhe="#6b7a45",
              arte=lambda: ramo_oliveira("#6b7a45"), arte_pos="middle", moldura="#a9a98c"),
    "c": dict(nome="Janela", fundo="noite",
              tinta="#f8ecd6", suave="#d8c6a6", detalhe="#e9b46f", arte=janela, arte_pos="middle"),
}


def bloco_frente(o, meta, volume, w, h) -> str:
    """Frente da capa numa caixa de w x h polegadas (já sem sangria)."""
    arte = o["arte"]()
    if o["arte_pos"] == "bottom":
        arte_css = f"left:0; right:0; bottom:{h*0.16:.2f}in; margin:auto; width:{w*0.78:.2f}in;"
    else:
        arte_css = f"left:0; right:0; top:{h*0.47:.2f}in; margin:auto; width:{w*0.42:.2f}in;"
    moldura = (f'<div style="position:absolute; inset:{w*0.06:.2f}in; border:1px solid {o["moldura"]};"></div>'
               if o.get("moldura") else "")
    return f"""
<div style="position:absolute; inset:0;">{moldura}
  <div style="position:absolute; top:{h*0.11:.2f}in; left:{w*0.1:.2f}in; right:{w*0.1:.2f}in; text-align:center;">
    <div style="font:600 {w*0.032:.3f}in 'Josefin Sans'; letter-spacing:.32em; color:{o['suave']}; text-transform:uppercase;">Volume {volume}</div>
    <div style="font:500 {w*0.118:.3f}in/1.02 'EB Garamond'; color:{o['tinta']}; margin-top:{h*0.035:.2f}in;">Como você<br>se sente hoje?</div>
    <div style="width:{w*0.12:.2f}in; height:1px; background:{o['detalhe']}; margin:{h*0.03:.2f}in auto;"></div>
    <div style="font:italic 400 {w*0.05:.3f}in 'EB Garamond'; color:{o['suave']};">{meta['subtitulo']}</div>
  </div>
  <div style="position:absolute; {arte_css}">{arte}</div>
  <div style="position:absolute; bottom:{h*0.07:.2f}in; left:0; right:0; text-align:center;
       font:600 {w*0.036:.3f}in 'Josefin Sans'; letter-spacing:.3em; text-transform:uppercase; color:{o['tinta']};">{meta['autor']}</div>
</div>"""


CONTRACAPA = """<p style="font:500 0.26in/1.15 'EB Garamond'; margin:0 0 0.16in;">Como você se sente hoje?</p>
<p>Ansioso. Sozinho. Cansado. Sempre medindo a própria vida pela vida dos outros.</p>
<p>Este devocional acompanha você por 120 dias, em quatro caminhos de 30 dias contra a ansiedade,
a solidão, o esgotamento e a comparação. Cada dia cabe em duas páginas: um texto bíblico, uma meditação
que começa pelo consolo, uma oração, um passo simples para hoje, uma pergunta para o pequeno grupo e,
para quem quiser ir mais fundo, o contexto da passagem.</p>
<p>Um bálsamo para a alma, que não esconde a verdade e confronta o pecado com amor, porque em Jesus
nenhuma dor tem a última palavra.</p>
<p style="font-style:italic;">Para ler sozinho, em família ou em pequenos grupos.</p>"""

BIO = "Prof. Rodrigo Niskier é professor e produz conteúdo didático de Teologia, Saúde e Tecnologia."


def css_fundo(o, w, h, nome, cx=None) -> str:
    if o["fundo"].startswith("#"):
        return o["fundo"]
    return f"url({fundo_png(o['fundo'], w, h, nome, cx)}) 0 0 / 100% 100% no-repeat"


def html_pagina(tamanho_w, tamanho_h, fundo, corpo) -> str:
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{FONT_CSS}
@page {{ size: {tamanho_w}in {tamanho_h}in; margin: 0; }}
html, body {{ margin:0; padding:0; }}
.pg {{ position:relative; width:{tamanho_w}in; height:{tamanho_h}in; background:{fundo}; overflow:hidden; }}
svg {{ width:100%; height:auto; display:block; }}
</style></head><body><div class="pg">{corpo}</div></body></html>"""


def renderizar(doc: str, pdf: Path):
    from weasyprint import HTML
    HTML(string=doc, base_url=str(RAIZ)).write_pdf(str(pdf))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--volume", type=int, default=1)
    ap.add_argument("--paginas", type=int, required=True)
    ap.add_argument("--papel", choices=list(ESPESSURA), default="creme")
    ap.add_argument("--opcoes", default="abc")
    a = ap.parse_args()
    meta = yaml.safe_load((RAIZ / "livro/pt/livro.yml").read_text(encoding="utf-8"))
    lombada = round(a.paginas * ESPESSURA[a.papel], 4)
    W, H = S + L + lombada + L + S, S + A + S
    SAIDA.mkdir(exist_ok=True)
    for k in a.opcoes:
        o = OPCOES[k]
        base = SAIDA / f"volume{a.volume}-opcao-{k}"
        # eBook: proporção 1:1,6 (KDP recomenda 1600 x 2560 px)
        ew, eh = 5.5, 8.8
        renderizar(html_pagina(ew, eh, css_fundo(o, ew, eh, f"{k}-ebook.png"), bloco_frente(o, meta, a.volume, ew, eh)), Path(f"{base}-ebook.pdf"))
        subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=92", "-scale-to-x", "1600", "-scale-to-y", "2560",
                        "-singlefile", f"{base}-ebook.pdf", f"{base}-ebook"], check=True)
        Path(f"{base}-ebook.pdf").unlink()
        # impresso: contracapa | lombada | frente
        fx = S + L + lombada                               # início da frente
        lomb_txt = lombada >= 0.30                         # texto na lombada só se couber com folga
        corpo = f"""
<div style="position:absolute; left:{fx:.4f}in; top:{S}in; width:{L}in; height:{A}in;">{bloco_frente(o, meta, a.volume, L, A)}</div>
<div style="position:absolute; left:{S + L:.4f}in; top:0; width:{lombada}in; height:{H}in;
     {'background:rgba(0,0,0,.06);' if k == 'b' else ''}"></div>
{f'''<div style="position:absolute; left:{S + L + lombada/2 - (A - 0.8)/2 - 0.04:.4f}in; top:{S + A/2 - lombada/2:.4f}in;
     width:{A - 0.8:.2f}in; height:{lombada:.4f}in; line-height:{lombada:.4f}in;
     transform: rotate(90deg); text-align:center; white-space:nowrap;
     font:500 {min(0.2, lombada*0.42):.3f}in 'EB Garamond'; color:{o['tinta']};">
     Como você se sente hoje?
     <span style="font:600 {min(0.11, lombada*0.22):.3f}in 'Josefin Sans'; letter-spacing:.25em; text-transform:uppercase; margin-left:.35in; color:{o['suave']};">Vol. {a.volume}</span>
     <span style="font:600 {min(0.11, lombada*0.22):.3f}in 'Josefin Sans'; letter-spacing:.25em; text-transform:uppercase; margin-left:.35in;">Niskier</span></div>''' if lomb_txt else ''}
<div style="position:absolute; left:{S + 0.55:.3f}in; top:{S + 1.05:.3f}in; width:{L - 1.1:.2f}in;
     font:400 0.142in/1.45 'EB Garamond'; color:{o['tinta']}; text-align:left;">
  <style>.pg p {{ margin:0 0 0.11in; }}</style>{CONTRACAPA}
  <div style="width:0.5in; height:1px; background:{o['detalhe']}; margin:0.22in 0 0.16in;"></div>
  <p style="font-size:0.122in; color:{o['suave']};">{BIO}</p>
</div>"""
        # área do código de barras da KDP (2 x 1,2 pol., canto inferior direito da contracapa): fica livre
        renderizar(html_pagina(W, H, css_fundo(o, W, H, f"{k}-impresso.png", fx + L / 2), corpo), Path(f"{base}-impresso.pdf"))
        subprocess.run(["pdftoppm", "-png", "-r", "90", "-singlefile", f"{base}-impresso.pdf", f"{base}-impresso-previa"], check=True)
        print(f"opção {k} ({o['nome']}): {base.name}-ebook.jpg, {base.name}-impresso.pdf")
    print(f"Lombada: {lombada:.3f} pol. ({a.paginas} páginas, papel {a.papel}). Capa inteira: {W:.3f} x {H:.3f} pol.")


if __name__ == "__main__":
    main()
