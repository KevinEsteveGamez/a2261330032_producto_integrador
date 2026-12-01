#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 050: Numero cubo perfecto (Armstrong)."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    suma = 0
    temporal = numero
    while temporal > 0:
        digito = temporal % 10
        temporal //= 10
        suma += digito * digito * digito

    if numero == suma:
        resultado = "CUBO PERFECTO"
    else:
        resultado = "NO ES CUBO PERFECTO"

    # Salida
    print()
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
