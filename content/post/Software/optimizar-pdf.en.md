---
title: Optimizing PDFs
description: Shrink a PDF with Ghostscript, for one file or a whole directory.
date: 2018-01-30
lastmod: 2026-12-17
slug: optimize-pdf
image: "/covers/software.png"
tags:
  - pdf
  - optimizar
  - linux
categories:
  - Software
---

To optimize a PDF we use _Ghostscript_. There are two ways to use it: on a single file or on a whole directory.


Optimize one PDF:

`./optimiza_pdf.sh file.pdf`

Optimize every PDF in a directory:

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

The script only replaces the original PDF if Ghostscript finishes without errors (the comments in it are in Spanish). Even so, try it on a copy first, because the result is not always smaller than the original.

You can download the script [here][script]


[script]: /code/optimiza_pdf.sh
