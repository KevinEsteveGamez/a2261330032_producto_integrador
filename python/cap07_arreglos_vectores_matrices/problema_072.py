#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 072: Numero mayor en un vector de 5 elementos."""


def main():
    numeros = [0] * 5

    # Entrada de datos
    for i in range(5):
        numeros[i] = int(input(f"Numero {i + 1}: "))

    # Proceso: inicializar mayor con el primer elemento del vector
    mayor = numeros[0]
    for i in range(5):
        if numeros[i] > mayor:
            mayor = numeros[i]

    # Salida de resultados
    print()
    print("Mayor:", mayor)


if __name__ == "__main__":
    main()
