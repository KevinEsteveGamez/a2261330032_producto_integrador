#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 059: Cantidad de multiplos de 5 hasta N (Para)."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))

    # Proceso: recorrer multiplos de 5 hasta numero con paso 5
    cantidad = 0
    for _ in range(5, numero + 1, 5):
        cantidad += 1

    # Salida de resultados
    print()
    print("Cantidad:", cantidad)


if __name__ == "__main__":
    main()
