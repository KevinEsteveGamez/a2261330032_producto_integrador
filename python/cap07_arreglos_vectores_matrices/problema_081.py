#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 081: Busqueda secuencial en una matriz 4x3."""


def main():
    matriz = [[0] * 3 for _ in range(4)]

    # Entrada de datos
    for i in range(4):
        for j in range(3):
            matriz[i][j] = int(input(f"Numero ({i},{j}): "))
    num_buscar = int(input("Numero a buscar: "))

    # Proceso: busqueda secuencial en matriz 4x3 (posiciones base 0)
    respuesta = "NO EXISTE"
    pos1 = -1
    pos2 = -1
    encontrado = False
    for i in range(4):
        for j in range(3):
            if matriz[i][j] == num_buscar:
                respuesta = "SI EXISTE"
                pos1 = i
                pos2 = j
                encontrado = True
                break
        if encontrado:
            break

    # Salida de resultados
    print()
    print("Respuesta:", respuesta)
    print("Posicion 1era Dim.:", pos1)
    print("Posicion 2da Dim.:", pos2)


if __name__ == "__main__":
    main()
