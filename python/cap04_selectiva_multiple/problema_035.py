#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 035: Nombre del mes y cantidad de dias (con anio bisiesto)."""


def main():
    # Entrada
    mes = int(input("Mes: "))
    anio = int(input("Anio: "))

    # Proceso
    dias = 0
    nombre_mes = ""
    match mes:
        case 1:
            dias = 31
            nombre_mes = "ENERO"
        case 2:
            if anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0):
                dias = 29
            else:
                dias = 28
            nombre_mes = "FEBRERO"
        case 3:
            dias = 31
            nombre_mes = "MARZO"
        case 4:
            dias = 30
            nombre_mes = "ABRIL"
        case 5:
            dias = 31
            nombre_mes = "MAYO"
        case 6:
            dias = 30
            nombre_mes = "JUNIO"
        case 7:
            dias = 31
            nombre_mes = "JULIO"
        case 8:
            dias = 31
            nombre_mes = "AGOSTO"
        case 9:
            dias = 30
            nombre_mes = "SEPTIEMBRE"
        case 10:
            dias = 31
            nombre_mes = "OCTUBRE"
        case 11:
            dias = 30
            nombre_mes = "NOVIEMBRE"
        case 12:
            dias = 31
            nombre_mes = "DICIEMBRE"

    # Salida
    print()
    print(f"Mes: {nombre_mes}")
    print(f"Dias: {dias}")


if __name__ == "__main__":
    main()
