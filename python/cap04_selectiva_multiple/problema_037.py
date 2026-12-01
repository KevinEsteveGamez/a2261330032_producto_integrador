#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 037: Puntaje en el lanzamiento de tres dados."""


def main():
    # Entrada
    dado1 = int(input("Dado 1: "))
    dado2 = int(input("Dado 2: "))
    dado3 = int(input("Dado 3: "))

    # Proceso
    if dado1 == 6 and dado2 == 6 and dado3 == 6:
        premio = "ORO"
    elif (dado1 == 6 and dado2 == 6) or (dado1 == 6 and dado3 == 6) or (dado2 == 6 and dado3 == 6):
        premio = "PLATA"
    elif dado1 == 6 or dado2 == 6 or dado3 == 6:
        premio = "BRONCE"
    else:
        premio = "PERDIO"

    # Salida
    print()
    print(f"Premio: {premio}")


if __name__ == "__main__":
    main()
