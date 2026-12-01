#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 033: Facultad de ingreso segun puntaje."""


def main():
    # Entrada
    puntaje = int(input("Puntaje: "))

    # Proceso
    if 70 <= puntaje <= 79:
        facultad = "CIENCIAS"
    elif 80 <= puntaje <= 89:
        facultad = "INDUSTRIAL"
    elif 90 <= puntaje <= 99:
        facultad = "ELECTRONICA"
    elif puntaje >= 100:
        facultad = "SISTEMAS"
    else:
        facultad = "NINGUNA"

    # Salida
    print()
    print(f"Facultad: {facultad}")


if __name__ == "__main__":
    main()
