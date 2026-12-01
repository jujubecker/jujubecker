#!/usr/bin/env python3
"""Orçamento de etiquetas/rótulos da M2: aproveitamento + custo de producao.

Le os precos de precos_etiquetas.csv, calcula quantas pecas cabem por m2 e por folha A3,
escolhe a modalidade mais barata e devolve o custo por etiqueta e o total.

Exemplos:
    python3 fornecedores/orcamento.py 5x5:10000 4x4:10000 3x3:10000
    python3 fornecedores/orcamento.py 5x5:10000 --redondo
    python3 fornecedores/orcamento.py 7x3:500 --material couche --laminacao
    python3 fornecedores/orcamento.py 5x5:10000 --margem 150
"""

import argparse
import csv
import glob
import math
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))

A3_L, A3_A = 29.7, 42.0   # cm
MARGEM_FOLHA = 0.7        # cm em cada borda da folha A3
ESPACO = 0.5              # cm entre pecas (2 mm de sangria de cada peca + 1 mm)
MIN_M2 = 1.0              # minimo cobrado na modalidade por m2, sobre a area TOTAL do item
HEX = math.sqrt(3) / 2    # fileiras alternadas: altura do passo em encaixe hexagonal


def brl(v, casas=2):
    return f"{v:,.{casas}f}".translate(str.maketrans(",.", ".,"))


def carregar_precos():
    """{(material, laminacao, unidade): preco} a partir da base."""
    tab = {}
    for caminho in glob.glob(os.path.join(BASE, "precos_etiquetas.csv")):
        with open(caminho, newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                if r.get("categoria") != "rotulo":
                    continue
                mat = "bopp" if "bopp" in r["material"].lower() else "couche"
                lam = "lamina" in r["produto"].lower()
                tab[(mat, lam, r["unidade_venda"])] = float(r["preco_unit_brl"])
    return tab


def cabem_por_folha(l, a):
    """Pecas de l x a cm numa folha A3, testando os dois sentidos."""
    ul, ua = A3_L - 2 * MARGEM_FOLHA, A3_A - 2 * MARGEM_FOLHA
    melhor = 0
    for x, y in ((l, a), (a, l)):
        if x > ul or y > ua:
            continue
        melhor = max(
            melhor,
            math.floor((ul + ESPACO) / (x + ESPACO)) * math.floor((ua + ESPACO) / (y + ESPACO)),
        )
    return melhor


def area_por_peca(l, a, redondo):
    """m2 ocupados por etiqueta. Redondo usa fileiras alternadas (-13,4% de area)."""
    cel = (l + ESPACO) * (a + ESPACO) / 1e4
    return cel * HEX if redondo else cel


def item(txt):
    """'5x5:10000' -> (largura, altura, quantidade)"""
    try:
        med, qtd = txt.split(":")
        l, a = (float(x) for x in med.lower().replace(",", ".").split("x"))
        return l, a, int(qtd)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"'{txt}' invalido - use LARGURAxALTURA:QUANTIDADE, ex.: 5x5:10000"
        )


def main():
    ap = argparse.ArgumentParser(description="Orcamento de etiquetas da M2.")
    ap.add_argument("itens", nargs="+", type=item, metavar="LxA:QTD",
                    help="ex.: 5x5:10000 4x4:10000")
    ap.add_argument("--material", choices=["bopp", "couche"], default="bopp",
                    help="padrao: bopp")
    ap.add_argument("--redondo", action="store_true",
                    help="rotulo redondo: usa encaixe hexagonal (+15,5%% de aproveitamento)")
    ap.add_argument("--laminacao", action="store_true", help="com laminacao brilho ou fosca")
    ap.add_argument("--margem", type=float, metavar="PCT",
                    help="acrescenta o preco de venda com esta margem sobre o custo, em %%")
    args = ap.parse_args()

    precos = carregar_precos()
    p_m2 = precos.get((args.material, args.laminacao, "m2"))
    p_a3 = precos.get((args.material, args.laminacao, "folha A3"))
    if p_m2 is None or p_a3 is None:
        print("Precos nao encontrados em precos_etiquetas.csv para essa combinacao.")
        return 1

    nome = "BOPP" if args.material == "bopp" else "Couche Brilho"
    forma = "redondo (encaixe alternado)" if args.redondo else "quadrado/retangular (grade)"
    print(f"Material: {nome}{' + laminacao' if args.laminacao else ''}  |  Formato: {forma}")
    print(f"Preco: R$ {brl(p_m2)}/m2  ·  R$ {brl(p_a3)}/folha A3  ·  minimo de {MIN_M2:.0f} m2")
    print(f"Montagem: {ESPACO*10:.0f} mm entre pecas, {MARGEM_FOLHA*10:.0f} mm de margem na folha")
    print()

    cab = (f"{'Etiqueta':<10}{'Qtd':>8}{'/m2':>7}{'/folha':>8}"
           f"{'Modalidade':>13}{'Consumo':>12}{'R$/etiq':>12}{'Total':>12}")
    print(cab)
    print("-" * len(cab))

    total_geral = 0.0
    area_total_m2 = 0.0
    usou_minimo = False
    for l, a, q in args.itens:
        apeca = area_por_peca(l, a, args.redondo)
        pf = cabem_por_folha(l, a)

        area = apeca * q
        custo_m2 = max(MIN_M2, area) * p_m2
        custo_a3 = math.ceil(q / pf) * p_a3 if pf else float("inf")

        if custo_m2 <= custo_a3:
            modo, custo = "m2", custo_m2
            cobrado = max(MIN_M2, area)
            if cobrado > area:
                usou_minimo = True
            consumo = f"{cobrado:.2f} m2" + ("*" if cobrado > area else "")
            area_total_m2 += cobrado
        else:
            folhas = math.ceil(q / pf)
            modo, custo = "folha A3", custo_a3
            consumo = f"{folhas} folha(s)"

        total_geral += custo
        print(f"{f'{l:g} x {a:g}':<10}{q:>8}{round(1/apeca):>7}{pf:>8}"
              f"{modo:>13}{consumo:>12}{brl(custo/q, 4):>12}{brl(custo):>12}")

    print("-" * len(cab))
    print(f"{'CUSTO DE PRODUCAO':<58}{'':>12}{brl(total_geral):>12}")
    if usou_minimo:
        print("* minimo de 1 m2 aplicado: cabem mais etiquetas pelo mesmo preco.")

    if args.margem is not None:
        venda = total_geral * (1 + args.margem / 100)
        print()
        print(f"Preco de venda com {args.margem:g}% de margem: R$ {brl(venda)}"
              f"   (lucro R$ {brl(venda - total_geral)})")
        for l, a, q in args.itens:
            apeca = area_por_peca(l, a, args.redondo)
            pf = cabem_por_folha(l, a)
            c = min(max(MIN_M2, apeca * q) * p_m2,
                    math.ceil(q / pf) * p_a3 if pf else float("inf"))
            print(f"  {f'{l:g} x {a:g}':<10}{q:>8} un   R$ {brl(c*(1+args.margem/100)/q, 4)}/etiqueta")

    print()
    print("Custo de material, imposto incluso. Nao inclui frete nem arte.")
    print("Prazo: 3 dias uteis" + (" + 1 pela laminacao" if args.laminacao else "") + ".")
    return 0


if __name__ == "__main__":
    sys.exit(main())
