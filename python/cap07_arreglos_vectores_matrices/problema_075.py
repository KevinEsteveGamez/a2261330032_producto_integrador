#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 075: Busqueda secuencial en un vector de 7 numeros."""


def main():
    numeros = [0] * 7

    # Entrada de datos
    for i in range(7):
        numeros[i] = int(input(f"Numero {i + 1}: "))
    num_buscar = int(input("Numero a buscar: "))

    # Proceso: busqueda secuencial en el vector (posicion base 0)
    respuesta = "NO EXISTE"
    posicion = -1
    for i in range(7):
        if numeros[i] == num_buscar:
            respuesta = "EXISTE"
            posicion = i
            break

    # Salida de resultados
    print()
    print("Respuesta:", respuesta)
    print("Posicion:", posicion)


if __name__ == "__main__":
    main()
