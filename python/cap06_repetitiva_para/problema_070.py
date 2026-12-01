#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 070: Multiplo antecesor de un numero."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))
    divisor = int(input("Divisor: "))

    # Proceso: recorrer en orden descendente desde numero-1 hasta 1
    respuesta = 0
    if divisor != 0:
        for i in range(numero - 1, 0, -1):
            if i % divisor == 0:
                respuesta = i
                break

    # Salida de resultados
    print()
    print("Respuesta:", respuesta)


if __name__ == "__main__":
    main()
