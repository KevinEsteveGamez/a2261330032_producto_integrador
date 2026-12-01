#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 045: Cantidad de digitos de un numero."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    cantidad = 0
    while numero > 0:
        numero //= 10
        cantidad += 1

    # Salida
    print()
    print(f"Cant. Digitos: {cantidad}")


if __name__ == "__main__":
    main()
