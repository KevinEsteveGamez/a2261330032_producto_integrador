#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 083: Numero mayor en una matriz 3x2."""


def main():
    matriz = [[0] * 2 for _ in range(3)]

    # Entrada de datos
    for i in range(3):
        for j in range(2):
            matriz[i][j] = int(input(f"Numero ({i},{j}): "))

    # Proceso: inicializar mayor con el primer elemento y buscar el maximo
    mayor = matriz[0][0]
    for i in range(3):
        for j in range(2):
            if matriz[i][j] > mayor:
                mayor = matriz[i][j]

    # Salida de resultados
    print()
    print("Mayor:", mayor)


if __name__ == "__main__":
    main()
