#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 039: Fecha del dia siguiente."""


def main():
    # Entrada
    dia = int(input("Dia: "))
    mes = int(input("Mes: "))
    anio = int(input("Anio: "))

    # Proceso
    dia_max = 0
    match mes:
        case 1 | 3 | 5 | 7 | 8 | 10 | 12:
            dia_max = 31
        case 4 | 6 | 9 | 11:
            dia_max = 30
        case 2:
            if anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0):
                dia_max = 29
            else:
                dia_max = 28

    dia += 1
    if dia > dia_max:
        dia = 1
        mes += 1
        if mes == 13:
            mes = 1
            anio += 1

    # Salida
    print()
    print(f"Dia: {dia}")
    print(f"Mes: {mes}")
    print(f"Anio: {anio}")


if __name__ == "__main__":
    main()
