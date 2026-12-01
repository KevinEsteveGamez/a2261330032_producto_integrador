#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 062: Determinar si un numero es perfecto."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))

    # Proceso: sumar los divisores propios del numero
    suma_divisores = 0
    for i in range(1, numero // 2 + 1):
        if numero % i == 0:
            suma_divisores += i

    if numero > 0 and numero == suma_divisores:
        resultado = "PERFECTO"
    else:
        resultado = "NO ES PERFECTO"

    # Salida de resultados
    print()
    print("Resultado:", resultado)


if __name__ == "__main__":
    main()
