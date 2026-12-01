#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 084: Ordenar cada columna de una matriz 3x2."""


def main():
    matriz = [[0] * 2 for _ in range(3)]

    # Entrada de datos
    for i in range(3):
        for j in range(2):
            matriz[i][j] = int(input(f"Numero ({i},{j}): "))

    # Proceso: ordenar cada columna mediante metodo burbuja
    limite_sup = 2
    for _ in range(limite_sup):
        for j in range(limite_sup):
            if matriz[j][0] > matriz[j + 1][0]:
                temporal = matriz[j][0]
                matriz[j][0] = matriz[j + 1][0]
                matriz[j + 1][0] = temporal
            if matriz[j][1] > matriz[j + 1][1]:
                temporal = matriz[j][1]
                matriz[j][1] = matriz[j + 1][1]
                matriz[j + 1][1] = temporal

    # Salida de resultados
    print()
    print("Ordenado por columnas")
    for i in range(3):
        for j in range(2):
            print(f"Numero ({i},{j}): {matriz[i][j]}")


if __name__ == "__main__":
    main()
