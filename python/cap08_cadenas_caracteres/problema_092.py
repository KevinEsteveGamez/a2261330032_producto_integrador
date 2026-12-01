#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 92: Generar codigo a partir de un nombre
# Capitulo 8: Cadenas de caracteres


def main():
    # Entrada
    n = input("Nombre: ")

    # Proceso
    p = n[0] if len(n) >= 1 else ""
    t = n[2] if len(n) >= 3 else ""
    u = n[-1] if len(n) >= 1 else ""
    l = str(len(n))
    c = p + t + u + l

    # Salida
    print()
    print("Codigo: " + c)


if __name__ == "__main__":
    main()
