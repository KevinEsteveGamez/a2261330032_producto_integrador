#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 91: Primeros N caracteres de un nombre
# Capitulo 8: Cadenas de caracteres


def main():
    # Entrada
    n = input("Nombre: ")
    c = int(input("Cantidad: ").strip())

    # Proceso
    r = n[:max(c, 0)]

    # Salida
    print()
    print("Respuesta: " + r)


if __name__ == "__main__":
    main()
