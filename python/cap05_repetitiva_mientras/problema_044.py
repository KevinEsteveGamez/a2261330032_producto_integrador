#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 044: Cantidad de multiplos de 5 hasta N (Mientras)."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    cantidad = 0
    indice = 1
    while indice <= numero:
        if indice % 5 == 0:
            cantidad += 1
        indice += 1

    # Salida
    print()
    print(f"Cantidad: {cantidad}")


if __name__ == "__main__":
    main()
