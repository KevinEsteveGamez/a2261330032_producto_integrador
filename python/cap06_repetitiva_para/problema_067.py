#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 067: Factorial de un numero (Para)."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))

    # Proceso: calcular el factorial 1 * 2 * ... * numero
    factorial = 1
    for i in range(1, numero + 1):
        factorial *= i

    # Salida de resultados
    print()
    print("Factorial:", factorial)


if __name__ == "__main__":
    main()
