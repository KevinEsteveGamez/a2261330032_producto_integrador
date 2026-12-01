#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 98: Par o impar con procedimiento ParImpar
# Capitulo 9: SubAlgoritmos (procedimientos y funciones)


def par_impar(num, res):
    # Procedimiento que modifica el resultado por referencia mediante lista
    if num % 2 == 0:
        res[0] = "PAR"
    else:
        res[0] = "IMPAR"


def main():
    # Entrada
    n = int(input("Numero: ").strip())

    # Proceso
    r = [""]
    par_impar(n, r)

    # Salida
    print()
    print("Resultado: " + r[0])


if __name__ == "__main__":
    main()
