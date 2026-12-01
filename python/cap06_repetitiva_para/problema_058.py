#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 058: Cantidad de pares en un rango (Para)."""


def main():
    # Entrada de datos
    num_inicial = int(input("Num. Inicial: "))
    num_final = int(input("Num. Final: "))

    # Proceso: contar numeros pares estrictamente entre num_inicial y num_final
    cant_pares = 0
    for i in range(num_inicial + 1, num_final):
        if i % 2 == 0:
            cant_pares += 1

    # Salida de resultados
    print()
    print("Cant. Pares:", cant_pares)


if __name__ == "__main__":
    main()
