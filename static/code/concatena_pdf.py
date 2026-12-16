#!/usr/bin/env python3
"""Concatena varios PDF en el orden indicado; el último argumento es el fichero de salida."""
import sys

from pypdf import PdfWriter

if len(sys.argv) < 4:
    sys.exit(f"Uso: {sys.argv[0]} entrada1.pdf entrada2.pdf [...] salida.pdf")

writer = PdfWriter()
for pdf in sys.argv[1:-1]:
    writer.append(pdf)  # copia también el índice (marcadores) de cada PDF
writer.write(sys.argv[-1])
