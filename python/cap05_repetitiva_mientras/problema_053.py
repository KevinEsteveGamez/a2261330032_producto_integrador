#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 053: Determinar si un numero es primo (Mientras)."""


def main():
    # Entrada
    numero = int(input("Numero: "))

    # Proceso
    bandera = numero >= 2
    indice = 2
    while indice <= numero // 2 and bandera:
        if numero % indice == 0:
            bandera = False
        indice += 1

    if bandera:
        respuesta = "ES PRIMO"
    else:
        respuesta = "NO ES PRIMO"

    # Salida
    print()
    print(f"Respuesta: {respuesta}")


if __name__ == "__main__":
    main()
