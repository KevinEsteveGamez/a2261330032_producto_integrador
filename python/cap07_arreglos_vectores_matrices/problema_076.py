#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 076: Elementos comunes entre dos vectores A y B."""


def main():
    arreglo_a = [0] * 4
    arreglo_b = [0] * 4

    # Entrada de datos del arreglo A
    print("Arreglo A")
    print("==========")
    for i in range(4):
        arreglo_a[i] = int(input(f"Numero {i + 1}: "))

    # Entrada de datos del arreglo B
    print()
    print("Arreglo B")
    print("==========")
    for i in range(4):
        arreglo_b[i] = int(input(f"Numero {i + 1}: "))

    # Proceso: contar cuantos elementos de A se encuentran en B
    cantidad = 0
    for i in range(4):
        for j in range(4):
            if arreglo_a[i] == arreglo_b[j]:
                cantidad += 1

    # Salida de resultados
    print()
    print("Cantidad:", cantidad)


if __name__ == "__main__":
    main()
