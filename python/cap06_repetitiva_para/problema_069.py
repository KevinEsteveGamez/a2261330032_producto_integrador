#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 069: Cantidad de numeros primos hasta N."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))

    # Proceso: contar cuantos numeros primos hay de 2 hasta numero
    cantidad = 0
    for i in range(2, numero + 1):
        es_primo = True
        for j in range(2, i // 2 + 1):
            if i % j == 0:
                es_primo = False
                break
        if es_primo:
            cantidad += 1

    # Salida de resultados
    print()
    print("Cantidad:", cantidad)


if __name__ == "__main__":
    main()
