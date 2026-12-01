#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 94: Frase sin espacios en blanco
# Capitulo 8: Cadenas de caracteres


def main():
    # Entrada
    f1 = input("Frase: ")

    # Proceso
    p = 0
    f2 = ""
    for i in range(len(f1)):
        if f1[i] == " ":
            t = f1[p:i]
            p = i + 1
            f2 = f2 + t
    t = f1[p:]
    f2 = f2 + t

    # Salida
    print()
    print("Frase sin espacios: " + f2)


if __name__ == "__main__":
    main()
