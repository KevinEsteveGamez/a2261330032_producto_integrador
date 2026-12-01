#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 074: Cantidad de numeros primos en un vector."""


def main():
    numeros = [0] * 5

    # Entrada de datos
    for i in range(5):
        numeros[i] = int(input(f"Numero {i + 1}: "))

    # Proceso: contar cuantos elementos del vector son primos
    cantidad = 0
    for i in range(5):
        es_primo = numeros[i] >= 2
        if es_primo:
            for j in range(2, numeros[i] // 2 + 1):
                if numeros[i] % j == 0:
                    es_primo = False
                    break
        if es_primo:
            cantidad += 1

    # Salida de resultados
    print()
    print("Cantidad:", cantidad)


if __name__ == "__main__":
    main()
