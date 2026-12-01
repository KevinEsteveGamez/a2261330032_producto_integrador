#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Utilidad para combinar el PDF de algoritmos transcritos a mano
con el PDF anexo de codigo fuente y corridas reales verificadas.
"""

import sys
from pathlib import Path
from pypdf import PdfWriter


def unir(rutas_entrada, ruta_salida):
    escritor = PdfWriter()
    total_paginas = 0
    for ruta in rutas_entrada:
        p = Path(ruta)
        if not p.exists():
            print(f"ERROR: No se encontro el archivo: {p}")
            sys.exit(1)
        escritor.append(str(p))
        print(f"Agregado: {p}")
    salida = Path(ruta_salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    with open(salida, "wb") as f:
        escritor.write(f)
    escritor.close()
    print(f"\nPDF final combinado creado en: {salida}")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Uso: python scripts/unir_pdfs.py <manuscrito.pdf> <anexo_codigo_corridas.pdf> <salida_final.pdf>")
        sys.exit(1)
    unir(sys.argv[1:-1], sys.argv[-1])
