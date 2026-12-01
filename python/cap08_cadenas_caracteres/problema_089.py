#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 89: Determinar si una letra es vocal (usando mayuscula)
# Capitulo 8: Cadenas de caracteres


def main():
    # Entrada
    entrada = input("Letra: ")
    l = entrada[0].upper() if len(entrada) > 0 else ""

    # Proceso
    if l == "A" or l == "E" or l == "I" or l == "O" or l == "U":
        r = "ES VOCAL"
    else:
        r = "NO ES VOCAL"

    # Salida
    print()
    print("Respuesta: " + r)


if __name__ == "__main__":
    main()
