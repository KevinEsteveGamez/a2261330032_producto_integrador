#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 026: Estacion del anio por numero (1 a 4)."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    match numero:
        case 1:
            estacion = "VERANO"
        case 2:
            estacion = "OTONO"
        case 3:
            estacion = "INVIERNO"
        case 4:
            estacion = "PRIMAVERA"
        case _:
            estacion = ""

    # Salida
    print()
    print(f"Estacion: {estacion}")


if __name__ == "__main__":
    main()
