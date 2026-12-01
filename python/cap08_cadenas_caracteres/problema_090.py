#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 90: Clasificar caracter (letra, numero o simbolo)
# Capitulo 8: Cadenas de caracteres


def main():
    # Entrada
    entrada = input("Caracter: ")
    c = entrada[0].upper() if len(entrada) > 0 else "\0"

    # Proceso
    a = ord(c)
    if 48 <= a <= 57:
        r = "ES NUMERO"
    elif 65 <= a <= 90:
        r = "ES LETRA"
    else:
        r = "ES SIMBOLO"

    # Salida
    print()
    print("Resultado: " + r)


if __name__ == "__main__":
    main()
