#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 101: Suma de vector de 5 enteros con funcion Sumar
# Capitulo 9: SubAlgoritmos (procedimientos y funciones)


def sumar(num):
    # Funcion para sumar los elementos de un vector de 5 enteros
    s = 0
    for i in range(5):
        s = s + num[i]
    return s


def main():
    # Entrada
    n = [0] * 5
    for i in range(5):
        n[i] = int(input("Numero " + str(i + 1) + ": ").strip())

    # Proceso
    s = sumar(n)

    # Salida
    print()
    print("Suma: " + str(s))


if __name__ == "__main__":
    main()
