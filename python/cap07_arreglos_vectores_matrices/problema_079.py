#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 079: Suma de cada columna de una matriz 4x3."""


def main():
    matriz = [[0] * 3 for _ in range(4)]

    # Entrada de datos
    for i in range(4):
        for j in range(3):
            matriz[i][j] = int(input(f"Numero ({i},{j}): "))

    # Proceso: acumular la suma de cada columna
    suma_col0 = 0
    suma_col1 = 0
    suma_col2 = 0
    for i in range(4):
        suma_col0 += matriz[i][0]
        suma_col1 += matriz[i][1]
        suma_col2 += matriz[i][2]

    # Salida de resultados
    print()
    print("Suma Col. 0:", suma_col0)
    print("Suma Col. 1:", suma_col1)
    print("Suma Col. 2:", suma_col2)


if __name__ == "__main__":
    main()
