#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 071: Suma de 5 numeros en un vector."""


def main():
    numeros = [0] * 5

    # Entrada de datos
    for i in range(5):
        numeros[i] = int(input(f"Numero {i + 1}: "))

    # Proceso: sumar los 5 elementos del vector
    suma = 0
    for i in range(5):
        suma += numeros[i]

    # Salida de resultados
    print()
    print("Suma:", suma)


if __name__ == "__main__":
    main()
