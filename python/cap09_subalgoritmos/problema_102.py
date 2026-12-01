#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 102: Ordenar vector de 4 enteros con procedimiento Ordenar
# Capitulo 9: SubAlgoritmos (procedimientos y funciones)


def ordenar(num):
    # Procedimiento de ordenamiento burbuja sobre lista de 4 enteros
    li = 0
    ls = 3
    for i in range(li, ls):
        for j in range(li, ls):
            if num[j] > num[j + 1]:
                tmp = num[j]
                num[j] = num[j + 1]
                num[j + 1] = tmp


def main():
    # Entrada
    n = [0] * 4
    for i in range(4):
        n[i] = int(input("Numero " + str(i + 1) + ": ").strip())

    # Proceso
    ordenar(n)

    # Salida
    print()
    print("Ordenado")
    for i in range(4):
        print("Numero " + str(i + 1) + ": " + str(n[i]))


if __name__ == "__main__":
    main()
