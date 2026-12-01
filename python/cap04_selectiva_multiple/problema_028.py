#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 028: Calculadora aritmetica basica (+, -, *, /)."""


def main():
    # Entrada
    texto_operacion = input("Operacion: ").strip()
    operacion = texto_operacion[0] if texto_operacion else ""
    numero1 = int(input("Numero 1: "))
    numero2 = int(input("Numero 2: "))

    # Proceso
    match operacion:
        case "+":
            resultado = numero1 + numero2
        case "-":
            resultado = numero1 - numero2
        case "*":
            resultado = numero1 * numero2
        case "/":
            if numero2 != 0:
                resultado = int(numero1 / numero2)
            else:
                resultado = 0
        case _:
            resultado = 0

    # Salida
    print()
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
