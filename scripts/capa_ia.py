#!/usr/bin/env python3
"""Opções de capa com arte de fundo gerada por IA (ChatGPT e Gemini).

A arte fica em capa/arte-ia/<nome>.png, sem nenhum texto. Este script aplica por cima
o título, o subtítulo e o autor, e monta a frente do eBook (1600 x 2560 px) e a capa
inteira do impresso para a KDP (contracapa, lombada e frente, sangria de 0,125 pol.).

Uso: python3 scripts/capa_ia.py --volume 1 --paginas 304 [--papel creme|branco] [--artes nome1,nome2]
"""
import argparse, subprocess, sys, yaml
from pathlib import Path
from PIL import Image, ImageFilter, ImageStat

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capa as base  # reaproveita fontes, contracapa, bio e medidas

RAIZ, SAIDA = base.RAIZ, base.SAIDA
ARTES = SAIDA / "arte-ia"
TMP = SAIDA / "fundos"
L, A, S = base.L, base.A, base.S

# ajustes de leitura por arte: até onde vai o véu do título e se a base é tratada como clara
AJUSTES = {"gemini-2-banco": dict(lim=0.52, forca=0.72, base_clara=True)}


def recorte(img, w, h):
    """Recorta a arte para a proporção w:h, mantendo o centro."""
    r = w / h
    if img.width / img.height > r:
        nw = int(img.height * r); x = (img.width - nw) // 2
        return img.crop((x, 0, x + nw, img.height))
    nh = int(img.width / r); y = (img.height - nh) // 2
    return img.crop((0, y, img.width, y + nh))


def clara(img, caixa):
    reg = img.crop(caixa).convert("L")
    return ImageStat.Stat(reg).mean[0] > 150


def veu(img, clara_topo, clara_base, aj=None):
    aj = aj or {}
    """Suaviza o alto e a base da arte para o texto ficar legível (sem caixas)."""
    img = img.convert("RGB")
    W, H = img.size
    camada = Image.new("RGB", (W, H), (246, 240, 228) if clara_topo else (24, 26, 34))
    masc = Image.new("L", (W, H), 0)
    px = masc.load()
    for y in range(H):
        t = y / (H - 1)
        a = 0
        lim = aj.get('lim', 0.42 if clara_topo else 0.50)
        if t < lim:                                    # alto: título
            u = 1 - t / lim; a = aj.get('forca', 0.62 if clara_topo else 0.66) * (u * u * (3 - 2 * u)) ** 0.7
        if t > 0.86:                                   # base: autor
            u = (t - 0.86) / 0.14; a = max(a, 0.45 * u * u)
        v = int(255 * a)
        for x in range(W):
            px[x, y] = v
    if clara_base != clara_topo:
        camada2 = Image.new("RGB", (W, H), (246, 240, 228) if clara_base else (24, 26, 34))
        m2 = Image.new("L", (W, H), 0); p2 = m2.load()
        for y in range(int(H * 0.86), H):
            u = (y / (H - 1) - 0.86) / 0.14
            for x in range(W):
                p2[x, y] = int(255 * 0.45 * u * u)
        for y in range(int(H * 0.86), H):
            for x in range(W):
                px[x, y] = 0 if px[x, y] and y / (H - 1) > 0.86 else px[x, y]
        img = Image.composite(camada2, img, m2)
    return Image.composite(camada, img, masc)


def cores(escura):
    """escura=True: texto escuro sobre fundo claro."""
    if escura:
        return dict(tinta="#26281f", suave="#4f5640", detalhe="#7a6a3a")
    return dict(tinta="#fbf4e8", suave="#efe0c6", detalhe="#e8c48a")


def frente(meta, volume, w, h, c_topo, c_base):
    return f"""
<div style="position:absolute; inset:0;">
  <div style="position:absolute; top:{h*0.085:.2f}in; left:{w*0.08:.2f}in; right:{w*0.08:.2f}in; text-align:center;">
    <div style="font:600 {w*0.032:.3f}in 'Josefin Sans'; letter-spacing:.32em; color:{c_topo['suave']}; text-transform:uppercase;">Volume {volume}</div>
    <div style="font:500 {w*0.122:.3f}in/1.02 'EB Garamond'; color:{c_topo['tinta']}; margin-top:{h*0.03:.2f}in;">Como você<br>se sente hoje?</div>
    <div style="width:{w*0.12:.2f}in; height:1px; background:{c_topo['detalhe']}; margin:{h*0.026:.2f}in auto;"></div>
    <div style="font:italic 500 {w*0.052:.3f}in 'EB Garamond'; color:{c_topo['suave']};">{meta['subtitulo']}</div>
  </div>
  <div style="position:absolute; bottom:{h*0.06:.2f}in; left:0; right:0; text-align:center;
       font:600 {w*0.037:.3f}in 'Josefin Sans'; letter-spacing:.3em; text-transform:uppercase; color:{c_base['tinta']};">{meta['autor']}</div>
</div>"""


def preparar_frente(arte, w_in, h_in, nome, aj=None):
    aj = aj or {}
    img = recorte(arte, w_in, h_in)
    if img.height < h_in * 300:  # leva a frente a 300 dpi, o mínimo que a KDP recomenda
        img = img.resize((round(w_in * 300), round(h_in * 300)), Image.LANCZOS)
    W, H = img.size
    ct = clara(img, (0, 0, W, int(H * 0.38)))
    cb = aj.get('base_clara', clara(img, (int(W * .2), int(H * 0.88), int(W * .8), H)))
    img = veu(img, ct, cb, aj)
    TMP.mkdir(parents=True, exist_ok=True)
    p = TMP / nome
    img.save(p)
    return p, cores(ct), cores(cb)


def fundo_verso(arte, w_in, h_in, nome):
    """Contracapa e lombada: a própria arte, ampliada, desfocada e suavizada."""
    img = recorte(arte, w_in, h_in)
    img = img.resize((max(1, img.width // 4), max(1, img.height // 4))).filter(ImageFilter.GaussianBlur(10))
    img = img.resize((int(w_in * 150), int(h_in * 150)), Image.LANCZOS)
    ct = clara(img, (0, 0, img.width, img.height))
    camada = Image.new("RGB", img.size, (246, 240, 228) if ct else (24, 26, 34))
    img = Image.blend(img.convert("RGB"), camada, 0.45)
    p = TMP / nome
    img.save(p)
    return p, cores(ct)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--volume", type=int, default=1)
    ap.add_argument("--paginas", type=int, required=True)
    ap.add_argument("--papel", choices=list(base.ESPESSURA), default="creme")
    ap.add_argument("--artes", default="")
    a = ap.parse_args()
    meta = yaml.safe_load((RAIZ / "livro/pt/livro.yml").read_text(encoding="utf-8"))
    lombada = round(a.paginas * base.ESPESSURA[a.papel], 4)
    W, H = S + L + lombada + L + S, S + A + S
    nomes = a.artes.split(",") if a.artes else sorted(p.stem for p in ARTES.glob("*.png"))
    for n in nomes:
        arte = Image.open(ARTES / f"{n}.png").convert("RGB")
        saida = SAIDA / f"volume{a.volume}-ia-{n}"
        # eBook 1600 x 2560
        ew, eh = 5.5, 8.8
        p, ct, cb = preparar_frente(arte, ew, eh, f"ia-{n}-ebook.png", AJUSTES.get(n))
        doc = base.html_pagina(ew, eh, f"url({p}) 0 0 / 100% 100% no-repeat", frente(meta, a.volume, ew, eh, ct, cb))
        base.renderizar(doc, Path(f"{saida}-ebook.pdf"))
        subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=92", "-scale-to-x", "1600", "-scale-to-y", "2560",
                        "-singlefile", f"{saida}-ebook.pdf", f"{saida}-ebook"], check=True)
        Path(f"{saida}-ebook.pdf").unlink()
        # impresso: contracapa | lombada | frente (a frente leva a sangria de cima, de baixo e da direita)
        fx = S + L + lombada
        pf, ct, cb = preparar_frente(arte, L + S, H, f"ia-{n}-frente.png", AJUSTES.get(n))
        pv, cv = fundo_verso(arte, fx, H, f"ia-{n}-verso.png")
        lomb = f'''<div style="position:absolute; left:{S + L + lombada/2 - (A - 0.8)/2 - 0.04:.4f}in; top:{S + A/2 - lombada/2:.4f}in;
     width:{A - 0.8:.2f}in; height:{lombada:.4f}in; line-height:{lombada:.4f}in;
     transform: rotate(90deg); text-align:center; white-space:nowrap;
     font:500 {min(0.2, lombada*0.42):.3f}in 'EB Garamond'; color:{cv['tinta']};">
     Como você se sente hoje?
     <span style="font:600 {min(0.11, lombada*0.22):.3f}in 'Josefin Sans'; letter-spacing:.25em; text-transform:uppercase; margin-left:.35in; color:{cv['suave']};">Vol. {a.volume}</span>
     <span style="font:600 {min(0.11, lombada*0.22):.3f}in 'Josefin Sans'; letter-spacing:.25em; text-transform:uppercase; margin-left:.35in;">Niskier</span></div>''' if lombada >= 0.30 else ""
        corpo = f"""
<div style="position:absolute; left:0; top:0; width:{fx:.4f}in; height:{H}in; background:url({pv}) 0 0 / 100% 100% no-repeat;"></div>
<div style="position:absolute; left:{fx:.4f}in; top:0; width:{L + S:.4f}in; height:{H}in; background:url({pf}) 0 0 / 100% 100% no-repeat;"></div>
<div style="position:absolute; left:{fx:.4f}in; top:{S}in; width:{L}in; height:{A}in;">{frente(meta, a.volume, L, A, ct, cb)}</div>
{lomb}
<div style="position:absolute; left:{S + 0.55:.3f}in; top:{S + 1.05:.3f}in; width:{L - 1.1:.2f}in;
     font:400 0.142in/1.45 'EB Garamond'; color:{cv['tinta']}; text-align:left;">
  <style>.pg p {{ margin:0 0 0.11in; }}</style>{base.CONTRACAPA}
  <div style="width:0.5in; height:1px; background:{cv['detalhe']}; margin:0.22in 0 0.16in;"></div>
  <p style="font-size:0.122in; color:{cv['suave']};">{base.BIO}</p>
</div>"""
        # a área do código de barras (2 x 1,2 pol., canto inferior direito da contracapa) fica livre
        base.renderizar(base.html_pagina(W, H, "#000", corpo), Path(f"{saida}-impresso.pdf"))
        subprocess.run(["pdftoppm", "-png", "-r", "90", "-singlefile", f"{saida}-impresso.pdf", f"{saida}-impresso-previa"], check=True)
        dpi = arte.height / H
        print(f"{n}: {saida.name}-ebook.jpg, {saida.name}-impresso.pdf (arte com cerca de {dpi:.0f} dpi no impresso)")
    print(f"Lombada: {lombada:.3f} pol. Capa inteira: {W:.3f} x {H:.3f} pol.")


if __name__ == "__main__":
    main()
