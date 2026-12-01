#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 065: Cantidad de positivos y negativos en un rango."""


def main():
    # Entrada de datos
    num_inicial = int(input("Num. Inicial: "))
    num_final = int(input("Num. Final: "))

    # Proceso: contar positivos y negativos en el rango excluyendo 0
    cant_positivo = 0
    cant_negativo = 0
    for i in range(num_inicial, num_final + 1):
        if i != 0:
            if i < 0:
                cant_negativo += 1
            else:
                cant_positivo += 1

    # Salida de resultados
    print()
    print("Cant. Positivo:", cant_positivo)
    print("Cant. Negativo:", cant_negativo)


if __name__ == "__main__":
    main()
