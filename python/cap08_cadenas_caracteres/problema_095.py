#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 95: Reemplazar espacios en blanco por asteriscos
# Capitulo 8: Cadenas de caracteres


def main():
    # Entrada
    f1 = input("Frase: ")

    # Proceso
    f2 = ""
    for i in range(len(f1)):
        c = f1[i]
        if c == " ":
            c = "*"
        f2 = f2 + c

    # Salida
    print()
    print("Frase encriptada: " + f2)


if __name__ == "__main__":
    main()
