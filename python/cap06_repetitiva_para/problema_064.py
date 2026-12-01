#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 064: Suma de serie de fracciones i/(i+1)."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))

    # Proceso: acumular la serie 1/2 + 2/3 + ... + (numero-1)/numero
    suma = 0.0
    for i in range(1, numero):
        suma += i / (i + 1)

    # Salida de resultados
    print()
    print(f"Suma: {suma:.6f}")


if __name__ == "__main__":
    main()
