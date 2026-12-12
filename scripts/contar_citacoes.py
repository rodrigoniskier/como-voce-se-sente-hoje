#!/usr/bin/env python3
"""Conta os versículos bíblicos citados por extenso no livro, por versão.

Lê o campo `versiculos` do cabeçalho de cada dia (livro/<lingua>/capNN-*/diaNN.md)
e gera:
    notas/citacoes.csv        uma linha por versículo citado (versão, capítulo, dia, versículo)
    notas/citacoes-resumo.md  totais por versão e por capítulo, comparados ao limite

Uso: python3 scripts/contar_citacoes.py [--lingua pt]
"""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lingua", default="pt")
    a = ap.parse_args()
    base = RAIZ / "livro" / a.lingua
    meta = yaml.safe_load((base / "livro.yml").read_text(encoding="utf-8"))
    limite = meta["versao_biblica"].get("limite_sem_pedido")
    sigla_principal = meta["versao_biblica"]["sigla"]

    linhas = []
    for pasta in sorted(base.glob("cap*")):
        for arq in sorted(pasta.glob("dia*.md")):
            cab = yaml.safe_load(arq.read_text(encoding="utf-8").split("---", 2)[1])
            for v in cab.get("versiculos", []):
                linhas.append({"versao": cab.get("versao", "?"), "capitulo": pasta.name,
                               "dia": cab["dia"], "versiculo": v})

    saida_csv = RAIZ / "notas" / "citacoes.csv"
    with saida_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["versao", "capitulo", "dia", "versiculo"])
        w.writeheader()
        w.writerows(linhas)

    por_versao = defaultdict(set)
    por_cap = Counter()
    por_livro = defaultdict(set)
    repetidos = Counter()
    for l in linhas:
        por_versao[l["versao"]].add(l["versiculo"])
        por_cap[(l["versao"], l["capitulo"])] += 1
        por_livro[(l["versao"], l["versiculo"].split()[0])].add(l["versiculo"])
        repetidos[(l["versao"], l["versiculo"])] += 1

    md = ["# Contagem de versículos citados", "",
          "Gerado por `scripts/contar_citacoes.py`. Não edite à mão.", "",
          "| Versão | Versículos diferentes citados | Limite sem pedido formal | Ainda disponíveis |",
          "|---|---|---|---|"]
    for versao, vs in sorted(por_versao.items()):
        lim = limite if versao == sigla_principal else None
        md.append(f"| {versao} | {len(vs)} | {lim or 'a definir'} | {lim - len(vs) if lim else '-'} |")
    md += ["", "## Por capítulo", "", "| Versão | Capítulo | Versículos |", "|---|---|---|"]
    for (versao, cap), n in sorted(por_cap.items()):
        md.append(f"| {versao} | {cap} | {n} |")
    md += ["", "## Por livro da Bíblia", "",
           "A SBB também limita a citação a 50% de um mesmo livro da Bíblia.", "",
           "| Versão | Livro | Versículos |", "|---|---|---|"]
    for (versao, livro), vs in sorted(por_livro.items(), key=lambda x: (-len(x[1]), x[0])):
        md.append(f"| {versao} | {livro} | {len(vs)} |")
    rep = [(k, n) for k, n in repetidos.items() if n > 1]
    if rep:
        md += ["", "## Versículos citados mais de uma vez", ""]
        md += [f"- {v} ({versao}): {n} vezes" for (versao, v), n in sorted(rep)]
    (RAIZ / "notas" / "citacoes-resumo.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    for versao, vs in sorted(por_versao.items()):
        print(f"{versao}: {len(vs)} versículos diferentes" + (f" de {limite}" if versao == sigla_principal and limite else ""))


if __name__ == "__main__":
    main()
