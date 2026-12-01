#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Problema 036: Precio por calidad y producto."""


def main():
    # Entrada
    calidad = int(input("Calidad: "))
    producto = int(input("Producto: "))

    # Proceso
    precio = 0
    match calidad:
        case 1:
            match producto:
                case 1:
                    precio = 5000
                case 2:
                    precio = 4500
                case 3:
                    precio = 4000
        case 2:
            match producto:
                case 1:
                    precio = 4500
                case 2:
                    precio = 4000
                case 3:
                    precio = 3500
        case 3:
            match producto:
                case 1:
                    precio = 4000
                case 2:
                    precio = 3500
                case 3:
                    precio = 3000

    # Salida
    print()
    print(f"Precio: {precio}")


if __name__ == "__main__":
    main()
