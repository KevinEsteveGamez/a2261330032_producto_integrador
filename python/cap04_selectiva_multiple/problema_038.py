#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 038: Validacion de una fecha (con anios bisiestos)."""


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

    if (0 < dia <= dia_max) and (0 < mes < 13) and anio > 0:
        respuesta = "CORRECTO"
    else:
        respuesta = "INCORRECTO"

    # Salida
    print()
    print(f"Respuesta: {respuesta}")


if __name__ == "__main__":
    main()
