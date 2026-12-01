#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 068: Determinar si un numero es primo (Para)."""


def main():
    # Entrada de datos
    numero = int(input("Numero: "))

    # Proceso: determinar si el numero es primo
    es_primo = numero >= 2
    if es_primo:
        for i in range(2, numero // 2 + 1):
            if numero % i == 0:
                es_primo = False
                break

    respuesta = "ES PRIMO" if es_primo else "NO ES PRIMO"

    # Salida de resultados
    print()
    print("Respuesta:", respuesta)


if __name__ == "__main__":
    main()
