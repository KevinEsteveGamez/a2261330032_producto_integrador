#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 066: Multiplos de M en un rango."""


def main():
    # Entrada de datos
    num_inicial = int(input("Num. Inicial: "))
    num_final = int(input("Num. Final: "))
    num_multiplo = int(input("Num. Multiplo: "))

    # Proceso: contar multiplos de num_multiplo en el rango
    cantidad = 0
    if num_multiplo != 0:
        for i in range(num_inicial, num_final + 1):
            if i % num_multiplo == 0:
                cantidad += 1

    # Salida de resultados
    print()
    print("Cantidad:", cantidad)


if __name__ == "__main__":
    main()
