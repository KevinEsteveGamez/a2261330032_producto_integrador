#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 055: Conversion de base 10 a otra base menor que 10."""


def main():
    # Entrada
    numero = int(input("Numero Base 10: "))
    base = int(input("Convertir a base: "))

    # Proceso
    resultado = 0
    factor = 1
    while numero > 0:
        digito = numero % base
        numero //= base
        resultado += digito * factor
        factor *= 10

    # Salida
    print()
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
