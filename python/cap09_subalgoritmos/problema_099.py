#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 99: Cantidad de digitos con funcion CantidadDigitos
# Capitulo 9: SubAlgoritmos (procedimientos y funciones)


def cantidad_digitos(num):
    # Funcion para contar los digitos de un numero entero positivo
    c = 0
    while num > 0:
        num = num // 10
        c = c + 1
    return c


def main():
    # Entrada
    n = int(input("Numero: ").strip())

    # Proceso
    c = cantidad_digitos(n)

    # Salida
    print()
    print("Cant. Digitos: " + str(c))


if __name__ == "__main__":
    main()
