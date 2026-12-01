#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 040: Conversion a numeros romanos (< 4000)."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    romano = ""
    if 0 < numero <= 3999:
        unidades = numero % 10
        numero //= 10
        decenas = numero % 10
        numero //= 10
        centenas = numero % 10
        numero //= 10
        millares = numero % 10

        match millares:
            case 1:
                romano += "M"
            case 2:
                romano += "MM"
            case 3:
                romano += "MMM"

        match centenas:
            case 1:
                romano += "C"
            case 2:
                romano += "CC"
            case 3:
                romano += "CCC"
            case 4:
                romano += "CD"
            case 5:
                romano += "D"
            case 6:
                romano += "DC"
            case 7:
                romano += "DCC"
            case 8:
                romano += "DCCC"
            case 9:
                romano += "CM"

        match decenas:
            case 1:
                romano += "X"
            case 2:
                romano += "XX"
            case 3:
                romano += "XXX"
            case 4:
                romano += "XL"
            case 5:
                romano += "L"
            case 6:
                romano += "LX"
            case 7:
                romano += "LXX"
            case 8:
                romano += "LXXX"
            case 9:
                romano += "XC"

        match unidades:
            case 1:
                romano += "I"
            case 2:
                romano += "II"
            case 3:
                romano += "III"
            case 4:
                romano += "IV"
            case 5:
                romano += "V"
            case 6:
                romano += "VI"
            case 7:
                romano += "VII"
            case 8:
                romano += "VIII"
            case 9:
                romano += "IX"

    # Salida
    print()
    print(f"Romano: {romano}")


if __name__ == "__main__":
    main()
