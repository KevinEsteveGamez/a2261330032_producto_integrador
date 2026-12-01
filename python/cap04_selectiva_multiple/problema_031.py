#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 031: Categoria de un alumno segun promedio."""


def main():
    # Entrada
    promedio = int(input("Promedio: "))

    # Proceso
    if 0 <= promedio <= 5:
        categoria = "PESIMO"
    elif 6 <= promedio <= 10:
        categoria = "MALO"
    elif 11 <= promedio <= 14:
        categoria = "REGULAR"
    elif 15 <= promedio <= 17:
        categoria = "BUENO"
    elif 18 <= promedio <= 20:
        categoria = "EXCELENTE"
    else:
        categoria = ""

    # Salida
    print()
    print(f"Categoria: {categoria}")


if __name__ == "__main__":
    main()
