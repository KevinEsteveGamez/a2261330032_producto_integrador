#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 063: Numeros amigos (Para)."""


def main():
    # Entrada de datos
    numero1 = int(input("Numero 1: "))
    numero2 = int(input("Numero 2: "))

    # Proceso: calcular la suma de divisores propios de cada numero
    suma1 = 0
    suma2 = 0

    for i in range(1, numero1 // 2 + 1):
        if numero1 % i == 0:
            suma1 += i

    for i in range(1, numero2 // 2 + 1):
        if numero2 % i == 0:
            suma2 += i

    if numero1 == suma2 and numero2 == suma1:
        resultado = "SON AMIGOS"
    else:
        resultado = "NO SON AMIGOS"

    # Salida de resultados
    print()
    print("Resultado:", resultado)


if __name__ == "__main__":
    main()
