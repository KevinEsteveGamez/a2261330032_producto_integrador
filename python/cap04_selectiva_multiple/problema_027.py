#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 027: Digito en letras (0 al 9)."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    match numero:
        case 0:
            letra = "CERO"
        case 1:
            letra = "UNO"
        case 2:
            letra = "DOS"
        case 3:
            letra = "TRES"
        case 4:
            letra = "CUATRO"
        case 5:
            letra = "CINCO"
        case 6:
            letra = "SEIS"
        case 7:
            letra = "SIETE"
        case 8:
            letra = "OCHO"
        case 9:
            letra = "NUEVE"
        case _:
            letra = ""

    # Salida
    print()
    print(f"Letra: {letra}")


if __name__ == "__main__":
    main()
