"""Leitor de pontos para o TP Bitmap.

Formato do ficheiro:
  - primeira linha: d, o número de dimensões
  - cada linha seguinte: d inteiros separados por espaços
  - linhas vazias são ignoradas

O identificador de um ponto é a ordem de leitura, a contar de 1.
"""

import sys


def ler_pontos(caminho):
    """Lê o ficheiro e devolve (d, lista de (id, coordenadas))."""
    with open(caminho, encoding="utf-8") as ficheiro:
        linhas = ficheiro.readlines()

    d = None
    pontos = []
    proximo_id = 1

    for numero_linha, linha in enumerate(linhas, start=1):
        texto = linha.strip()
        if not texto:
            continue

        valores = texto.split()
        try:
            inteiros = [int(valor) for valor in valores]
        except ValueError as erro:
            raise ValueError(
                f"linha {numero_linha}: só são aceites inteiros"
            ) from erro

        if d is None:
            if len(inteiros) != 1:
                raise ValueError(
                    "a primeira linha deve conter apenas d, o número de dimensões"
                )
            d = inteiros[0]
            if d < 1:
                raise ValueError("d deve ser um inteiro positivo")
            continue

        if len(inteiros) != d:
            raise ValueError(
                f"linha {numero_linha}: esperados {d} valores, encontrados {len(inteiros)}"
            )

        pontos.append((proximo_id, inteiros))
        proximo_id += 1

    if d is None:
        raise ValueError("ficheiro vazio: falta a linha com o número de dimensões")

    return d, pontos


def mostrar_pontos(d, pontos):
    """Mostra a dimensão e cada ponto com o seu identificador."""
    print(f"d = {d}")
    for identificador, coordenadas in pontos:
        valores = " ".join(str(valor) for valor in coordenadas)
        print(f"id {identificador}: {valores}")


def main():
    if len(sys.argv) != 2:
        print("Uso: python3 leitor.py <ficheiro>", file=sys.stderr)
        sys.exit(1)

    caminho = sys.argv[1]
    try:
        d, pontos = ler_pontos(caminho)
    except FileNotFoundError:
        print(f"Ficheiro não encontrado: {caminho}", file=sys.stderr)
        sys.exit(1)
    except ValueError as erro:
        print(f"Erro de leitura: {erro}", file=sys.stderr)
        sys.exit(1)

    mostrar_pontos(d, pontos)


if __name__ == "__main__":
    main()
