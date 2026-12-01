#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 034: Importe de examen de admision."""


def main():
    # Entrada
    texto_colegio = input("Colegio: ").strip().upper()
    colegio = texto_colegio[0] if texto_colegio else ""
    texto_nivel = input("Nivel: ").strip().upper()
    nivel = texto_nivel[0] if texto_nivel else ""

    # Proceso
    monto_pagar = 0
    match colegio:
        case "N":
            match nivel:
                case "A":
                    monto_pagar = 300
                case "B":
                    monto_pagar = 200
                case "C":
                    monto_pagar = 100
        case "P":
            match nivel:
                case "A":
                    monto_pagar = 400
                case "B":
                    monto_pagar = 300
                case "C":
                    monto_pagar = 200

    # Salida
    print()
    print(f"Monto a pagar: {monto_pagar}")


if __name__ == "__main__":
    main()
