#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 051: Cociente y residuo por restas sucesivas."""


def main():
    # Entrada
    numerador = int(input("Numerador: "))
    denominador = int(input("Denominador: "))

    # Proceso
    cociente = 0
    residuo = numerador
    while residuo >= denominador:
        residuo -= denominador
        cociente += 1

    # Salida
    print()
    print(f"Cociente: {cociente}")
    print(f"Residuo: {residuo}")


if __name__ == "__main__":
    main()
