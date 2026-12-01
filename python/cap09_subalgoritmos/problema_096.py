#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 96: Suma de dos enteros con funcion Sumar
# Capitulo 9: SubAlgoritmos (procedimientos y funciones)


def sumar(num1, num2):
    # Funcion para sumar dos enteros
    s = num1 + num2
    return s


def main():
    # Entrada
    n1 = int(input("Numero 1: ").strip())
    n2 = int(input("Numero 2: ").strip())

    # Proceso
    s = sumar(n1, n2)

    # Salida
    print()
    print("Suma: " + str(s))


if __name__ == "__main__":
    main()
