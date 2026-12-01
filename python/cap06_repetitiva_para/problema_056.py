#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 056: Suma de los primeros N numeros naturales (Para)."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))

    # Proceso: acumular la suma de 1 hasta numero usando for
    suma = 0
    for i in range(1, numero + 1):
        suma += i

    # Salida de resultados
    print()
    print("Suma:", suma)


if __name__ == "__main__":
    main()
