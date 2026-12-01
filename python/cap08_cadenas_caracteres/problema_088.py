#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 88: Codigo ASCII de un caracter
# Capitulo 8: Cadenas de caracteres


def main():
    # Entrada
    entrada = input("Caracter: ")
    c = entrada[0] if len(entrada) > 0 else "\0"

    # Proceso
    a = ord(c)

    # Salida
    print()
    print("ASCII: " + str(a))


if __name__ == "__main__":
    main()
