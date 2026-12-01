#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 080: Cantidad de pares e impares en una matriz 3x2."""


def main():
    matriz = [[0] * 2 for _ in range(3)]

    # Entrada de datos
    for i in range(3):
        for j in range(2):
            matriz[i][j] = int(input(f"Numero ({i},{j}): "))

    # Proceso: contar elementos pares e impares de la matriz
    cant_pares = 0
    cant_impares = 0
    for i in range(3):
        for j in range(2):
            if matriz[i][j] % 2 == 0:
                cant_pares += 1
            else:
                cant_impares += 1

    # Salida de resultados
    print()
    print("Cant. Pares:", cant_pares)
    print("Cant. Impares:", cant_impares)


if __name__ == "__main__":
    main()
