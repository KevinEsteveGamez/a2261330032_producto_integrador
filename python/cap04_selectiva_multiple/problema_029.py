#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 029: Determinar si una letra es vocal (selectiva multiple)."""


def main():
    # Entrada
    texto_letra = input("Letra: ").strip()
    letra = texto_letra[0] if texto_letra else ""

    # Proceso
    if letra == "a" or letra == "A":
        resultado = "ES VOCAL"
    elif letra == "e" or letra == "E":
        resultado = "ES VOCAL"
    elif letra == "i" or letra == "I":
        resultado = "ES VOCAL"
    elif letra == "o" or letra == "O":
        resultado = "ES VOCAL"
    elif letra == "u" or letra == "U":
        resultado = "ES VOCAL"
    else:
        resultado = "NO ES VOCAL"

    # Salida
    print()
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
