#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 052: Numero capicua."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    inverso = 0
    temporal = numero
    while temporal > 0:
        digito = temporal % 10
        temporal //= 10
        inverso = inverso * 10 + digito

    if numero == inverso:
        resultado = "ES CAPICUA"
    else:
        resultado = "NO ES CAPICUA"

    # Salida
    print()
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
