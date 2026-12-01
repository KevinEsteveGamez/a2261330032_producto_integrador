#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 043: Cantidad de pares en un rango (Mientras)."""


def main():
    # Entrada
    num_inicial = int(input("Num. Inicial: "))
    num_final = int(input("Num. Final: "))

    # Proceso
    cant_pares = 0
    indice = num_inicial + 1
    while indice < num_final:
        if indice % 2 == 0:
            cant_pares += 1
        indice += 1

    # Salida
    print()
    print(f"Cant. Pares: {cant_pares}")


if __name__ == "__main__":
    main()
