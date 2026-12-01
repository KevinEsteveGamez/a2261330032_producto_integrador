#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 082: Suma de dos matrices 2x2."""


def main():
    matriz_a = [[0] * 2 for _ in range(2)]
    matriz_b = [[0] * 2 for _ in range(2)]
    matriz_c = [[0] * 2 for _ in range(2)]

    # Entrada de datos de la matriz A
    print("Arreglo A")
    print("==========")
    for i in range(2):
        for j in range(2):
            matriz_a[i][j] = int(input(f"Numero ({i},{j}): "))

    # Entrada de datos de la matriz B
    print()
    print("Arreglo B")
    print("==========")
    for i in range(2):
        for j in range(2):
            matriz_b[i][j] = int(input(f"Numero ({i},{j}): "))

    # Proceso: sumar matriz A y matriz B en matriz C
    for i in range(2):
        for j in range(2):
            matriz_c[i][j] = matriz_a[i][j] + matriz_b[i][j]

    # Salida de resultados
    print()
    print("Arreglo C")
    print("==========")
    for i in range(2):
        for j in range(2):
            print(f"Numero ({i},{j}): {matriz_c[i][j]}")


if __name__ == "__main__":
    main()
