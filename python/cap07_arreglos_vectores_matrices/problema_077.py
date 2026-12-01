#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 077: Ordenamiento burbuja de 4 numeros."""


def main():
    numeros = [0] * 4

    # Entrada de datos
    for i in range(4):
        numeros[i] = int(input(f"Numero {i + 1}: "))

    # Proceso: ordenamiento por intercambio (metodo burbuja)
    limite_inf = 0
    limite_sup = len(numeros) - 1
    for _ in range(limite_inf, limite_sup):
        for j in range(limite_inf, limite_sup):
            if numeros[j] > numeros[j + 1]:
                temporal = numeros[j]
                numeros[j] = numeros[j + 1]
                numeros[j + 1] = temporal

    # Salida de resultados
    print()
    print("Ordenado")
    for i in range(4):
        print(f"Numero {i + 1}: {numeros[i]}")


if __name__ == "__main__":
    main()
