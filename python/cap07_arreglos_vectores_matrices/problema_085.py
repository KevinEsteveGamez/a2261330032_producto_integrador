#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 085: Ordenar todos los elementos de una matriz 3x3."""


def main():
    matriz = [[0] * 3 for _ in range(3)]
    vector_aux = [0] * 9

    # Entrada de datos
    for i in range(3):
        for j in range(3):
            matriz[i][j] = int(input(f"Numero ({i},{j}): "))

    # Proceso: aplanar la matriz 3x3 en un vector de 9 elementos
    indice = 0
    for i in range(3):
        for j in range(3):
            vector_aux[indice] = matriz[i][j]
            indice += 1

    # Ordenamiento burbuja sobre el vector auxiliar
    limite_sup = len(vector_aux) - 1
    for _ in range(limite_sup):
        for j in range(limite_sup):
            if vector_aux[j] > vector_aux[j + 1]:
                temporal = vector_aux[j + 1]
                vector_aux[j + 1] = vector_aux[j]
                vector_aux[j] = temporal

    # Regresar el vector ordenado a la matriz 3x3
    indice = 0
    for i in range(3):
        for j in range(3):
            matriz[i][j] = vector_aux[indice]
            indice += 1

    # Salida de resultados
    print()
    print("Ordenado")
    for i in range(3):
        for j in range(3):
            print(f"Numero ({i},{j}): {matriz[i][j]}")


if __name__ == "__main__":
    main()
