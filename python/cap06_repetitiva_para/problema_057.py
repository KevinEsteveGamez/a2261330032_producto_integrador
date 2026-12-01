#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 057: Cantidad de enteros en un rango (Para)."""


def main():
    # Entrada de datos
    num_inicial = int(input("Num. Inicial: "))
    num_final = int(input("Num. Final: "))

    # Proceso: contar enteros estrictamente entre num_inicial y num_final
    cantidad = 0
    for _ in range(num_inicial + 1, num_final):
        cantidad += 1

    # Salida de resultados
    print()
    print("Cantidad:", cantidad)


if __name__ == "__main__":
    main()
