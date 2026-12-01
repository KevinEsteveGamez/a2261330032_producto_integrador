#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 078: Suma de elementos de una matriz 3x2."""


def main():
    matriz = [[0] * 2 for _ in range(3)]

    # Entrada de datos
    for i in range(3):
        for j in range(2):
            matriz[i][j] = int(input(f"Numero ({i},{j}): "))

    # Proceso: sumar todos los elementos de la matriz 3x2
    suma = 0
    for i in range(3):
        for j in range(2):
            suma += matriz[i][j]

    # Salida de resultados
    print()
    print("Suma:", suma)


if __name__ == "__main__":
    main()
