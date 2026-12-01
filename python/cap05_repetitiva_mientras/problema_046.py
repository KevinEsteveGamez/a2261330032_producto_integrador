#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 046: Cantidad de digitos pares de un numero."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    cantidad = 0
    while numero > 0:
        digito = numero % 10
        if digito % 2 == 0:
            cantidad += 1
        numero //= 10

    # Salida
    print()
    print(f"Cant. Digito pares: {cantidad}")


if __name__ == "__main__":
    main()
