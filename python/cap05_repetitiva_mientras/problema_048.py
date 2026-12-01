#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 048: Numeros amigos (Mientras)."""


def main():
    # Entrada
    numero1 = int(input("Numero 1: "))
    numero2 = int(input("Numero 2: "))

    # Proceso
    suma1 = 0
    indice = 1
    while indice <= numero1 // 2:
        if numero1 % indice == 0:
            suma1 += indice
        indice += 1

    suma2 = 0
    indice = 1
    while indice <= numero2 // 2:
        if numero2 % indice == 0:
            suma2 += indice
        indice += 1

    if numero1 == suma2 and numero2 == suma1:
        resultado = "SON AMIGOS"
    else:
        resultado = "NO SON AMIGOS"

    # Salida
    print()
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
