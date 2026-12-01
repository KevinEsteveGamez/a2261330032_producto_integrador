#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 049: Inverso de un numero entero (Mientras)."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    inverso = 0
    while numero > 0:
        digito = numero % 10
        numero //= 10
        inverso = inverso * 10 + digito

    # Salida
    print()
    print(f"Inverso: {inverso}")


if __name__ == "__main__":
    main()
