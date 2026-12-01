#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 042: Cantidad de enteros en un rango (Mientras)."""


def main():
    # Entrada
    num_inicial = int(input("Num. Inicial: "))
    num_final = int(input("Num. Final: "))

    # Proceso
    cantidad = 0
    indice = num_inicial + 1
    while indice < num_final:
        cantidad += 1
        indice += 1

    # Salida
    print()
    print(f"Cantidad: {cantidad}")


if __name__ == "__main__":
    main()
