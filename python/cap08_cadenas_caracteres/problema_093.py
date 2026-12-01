#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 93: Contar repeticiones de una letra en una frase
# Capitulo 8: Cadenas de caracteres


def main():
    # Entrada
    f = input("Frase: ")
    l = input("Letra: ")

    # Proceso
    letra_mayus = l[0].upper() if len(l) > 0 else ""
    c = 0
    for i in range(len(f)):
        if f[i].upper() == letra_mayus:
            c = c + 1

    # Salida
    print()
    print("Cantidad: " + str(c))


if __name__ == "__main__":
    main()
