#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 047: Digito mayor de un numero."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    mayor = 0
    while numero > 0:
        digito = numero % 10
        if digito > mayor:
            mayor = digito
        numero //= 10

    # Salida
    print()
    print(f"Digito mayor: {mayor}")


if __name__ == "__main__":
    main()
