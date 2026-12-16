---
title: Optimizar PDF's
description: Reducir el tamaño de un PDF con Ghostscript, para un fichero o para todo un directorio.
date: 2018-01-30
lastmod: 2026-12-17
slug: optimizar-pdf
image: "/covers/software.png"
tags:
  - pdf
  - optimizar
  - linux
categories:
  - Software
---

Para optimizar un pdf usaremos la herramienta _Ghostscript_. Tenemos 2 formas de utilizarlo: para un único fichero o en un directorio.


Optimizar un pdf:

`./optimiza_pdf.sh fichero.pdf`

Optimizar todos los pdf que hay en un directorio:

`find . -type f -name "*.pdf" -exec ./optimiza_pdf.sh {} \;`


```bash
#!/bin/bash
# Optimiza un PDF con Ghostscript; recibe el PDF como argumento.
# Para todo un directorio: find . -type f -name "*.pdf" -exec ./optimiza_pdf.sh {} \;
set -euo pipefail

TEMP=$(mktemp --suffix=.pdf)
trap 'rm -f "$TEMP"' EXIT

echo "$1"
# Solo se sustituye el original si Ghostscript termina bien
gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 -dNOPAUSE -dQUIET -dBATCH -sOutputFile="$TEMP" "$1" && cp "$TEMP" "$1"
```

El script solo sustituye el pdf original si Ghostscript termina sin errores; aun así, prueba primero con una copia, porque el resultado no siempre ocupa menos que el original.

Puedes descargar el script [pulsando aquí][script]


[script]: /code/optimiza_pdf.sh

