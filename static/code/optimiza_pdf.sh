#!/bin/bash
# Optimiza un PDF con Ghostscript; recibe el PDF como argumento.
# Para todo un directorio: find . -type f -name "*.pdf" -exec ./optimiza_pdf.sh {} \;
set -euo pipefail

TEMP=$(mktemp --suffix=.pdf)
trap 'rm -f "$TEMP"' EXIT

echo "$1"
# Solo se sustituye el original si Ghostscript termina bien
gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 -dNOPAUSE -dQUIET -dBATCH -sOutputFile="$TEMP" "$1" && cp "$TEMP" "$1"
