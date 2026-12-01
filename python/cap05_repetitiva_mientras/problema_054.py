#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 054: Validar si un numero pertenece a una base."""


def main():
    # Entrada
    numero = int(input("Numero: "))
    base = int(input("Base: "))

    # Proceso
    bandera = True
    while numero > 0 and bandera:
        digito = numero % 10
        numero //= 10
        if digito >= base:
            bandera = False

    if bandera:
        resultado = "BASE CORRECTA"
    else:
        resultado = "BASE INCORRECTA"

    # Salida
    print()
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
