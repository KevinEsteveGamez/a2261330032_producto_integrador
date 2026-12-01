#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 060: Suma de pares e impares hasta N."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))

    # Proceso: sumar impares y pares hasta numero
    suma_pares = 0
    suma_impares = 0
    for i in range(1, numero + 1, 2):
        suma_impares += i
    for i in range(2, numero + 1, 2):
        suma_pares += i

    # Salida de resultados
    print()
    print("Suma pares:", suma_pares)
    print("Suma impares:", suma_impares)


if __name__ == "__main__":
    main()
