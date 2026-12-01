#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 97: Mayor de dos enteros con funcion Mayor
# Capitulo 9: SubAlgoritmos (procedimientos y funciones)


def mayor(n1, n2):
    # Funcion para determinar el mayor de dos enteros
    m = 0
    if n1 > n2:
        m = n1
    if n2 > n1:
        m = n2
    return m


def main():
    # Entrada
    n1 = int(input("Numero 1: ").strip())
    n2 = int(input("Numero 2: ").strip())

    # Proceso
    m = mayor(n1, n2)

    # Salida
    print()
    print("Mayor: " + str(m))


if __name__ == "__main__":
    main()
