#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 100: Factorial con funcion Factorial
# Capitulo 9: SubAlgoritmos (procedimientos y funciones)


def factorial(num):
    # Funcion para calcular el factorial de un numero entero
    f = 1
    for i in range(1, num + 1):
        f = f * i
    return f


def main():
    # Entrada
    n = int(input("Numero: ").strip())

    # Proceso
    f = factorial(n)

    # Salida
    print()
    print("Factorial: " + str(f))


if __name__ == "__main__":
    main()
