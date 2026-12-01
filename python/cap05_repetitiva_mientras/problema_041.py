#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 041: Suma de los primeros N numeros naturales (Mientras)."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    suma = 0
    indice = 1
    while indice <= numero:
        suma += indice
        indice += 1

    # Salida
    print()
    print(f"Suma: {suma}")


if __name__ == "__main__":
    main()
