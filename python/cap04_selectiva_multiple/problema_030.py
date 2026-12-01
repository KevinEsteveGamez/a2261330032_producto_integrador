#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 030: Estacion del anio segun numero de mes."""


def main():
    # Entrada
    mes = int(input("Mes: "))

    # Proceso
    match mes:
        case 1 | 2 | 3:
            estacion = "VERANO"
        case 4 | 5 | 6:
            estacion = "OTONO"
        case 7 | 8 | 9:
            estacion = "INVIERNO"
        case 10 | 11 | 12:
            estacion = "PRIMAVERA"
        case _:
            estacion = ""

    # Salida
    print()
    print(f"Estacion: {estacion}")


if __name__ == "__main__":
    main()
