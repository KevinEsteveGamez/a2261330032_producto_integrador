#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 061: Cuadrado mediante suma de impares."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))

    # Proceso: N^2 = suma de los primeros N impares (2*i - 1)
    cuadrado = 0
    for i in range(1, numero + 1):
        cuadrado += 2 * i - 1

    # Salida de resultados
    print()
    print("Cuadrado:", cuadrado)


if __name__ == "__main__":
    main()
