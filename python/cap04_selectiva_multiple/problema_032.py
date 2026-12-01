#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 032: Estacion del anio segun dia y mes."""


def main():
    # Entrada
    dia = int(input("Dia: "))
    mes = int(input("Mes: "))

    # Proceso
    estacion = ""
    match mes:
        case 1 | 2 | 3:
            estacion = "VERANO"
            if mes == 3 and dia > 20:
                estacion = "OTONO"
        case 4 | 5 | 6:
            estacion = "OTONO"
            if mes == 6 and dia > 21:
                estacion = "INVIERNO"
        case 7 | 8 | 9:
            estacion = "INVIERNO"
            if mes == 9 and dia > 22:
                estacion = "PRIMAVERA"
        case 10 | 11 | 12:
            estacion = "PRIMAVERA"
            if mes == 12 and dia > 20:
                estacion = "VERANO"
        case _:
            estacion = ""

    # Salida
    print()
    print(f"Estacion: {estacion}")


if __name__ == "__main__":
    main()
