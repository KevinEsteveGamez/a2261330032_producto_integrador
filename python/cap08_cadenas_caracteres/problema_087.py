#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Problema 87: Nombre y apellido en mayuscula separados por coma
# Capitulo 8: Cadenas de caracteres


def main():
    # Entrada
    nom = input("Nombre: ")
    ape = input("Apellido: ")

    # Proceso
    nom_ape = (nom + ", " + ape).upper()

    # Salida
    print()
    print("Nombre y Apellido: " + nom_ape)


if __name__ == "__main__":
    main()
