#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 073: Multiplos de un divisor en un vector de 5 numeros."""


def main():
    numeros = [0] * 5

    # Entrada de datos
    for i in range(5):
        numeros[i] = int(input(f"Numero {i + 1}: "))
    divisor = int(input("Divisor: "))

    # Proceso: contar cuantos elementos son multiplos del divisor
    cantidad = 0
    if divisor != 0:
        for i in range(5):
            if numeros[i] % divisor == 0:
                cantidad += 1

    # Salida de resultados
    print()
    print("Cantidad:", cantidad)


if __name__ == "__main__":
    main()
