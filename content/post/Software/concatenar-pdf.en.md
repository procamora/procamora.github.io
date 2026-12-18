---
title: Merging PDFs
description: How to merge several PDFs into one, trying to keep the internal structure (the table of contents) of the merged files.
date: 2016-05-11
lastmod: 2026-12-17
slug: merge-pdf
image: "/covers/software.png"
tags:
  - pdf
  - pdfunite
  - gs
  - markdown
  - linux
  - ghostscript
  - pdfjam
  - imagemagick
  - smallpdf
  - python
  - pypdf
categories:
  - Software
---


# Introduction

The goal is to merge several PDFs into a single PDF, trying to keep the internal structure of the merged files.


There are several ways to do it:

- [Command line](#header1):
    - [pdfunite](#mark0)
    - [ImageMagick](#mark1)
    - [pdfjam](#mark2)
    - [Ghostscript](#mark3)
- [Libraries](#header2):
    - [Python](#mark4)
- [Online](#header3):
    - [smallpdf](#mark5)
- [Summary](#header4)
- [Conclusion](#header5)



# Command line {#header1}

- [pdfunite](#mark0)
- [ImageMagick](#mark1)
- [pdfjam](#mark2)
- [Ghostscript](#mark3)


## Pdfunite {#mark0}

[Pdfunite][pdfunite] is a very simple poppler tool to merge PDFs. It installs quickly and works well, but it drops the table of contents.


[pdfunite]: https://poppler.freedesktop.org/

### Installation

Just install the `poppler-utils` package, which includes it.

```
dnf install poppler-utils
```

### Merging

Pass the PDFs to pdfunite as arguments, in the order they should appear; the last argument is the name of the resulting PDF.

```
pdfunite pdf1.pdf pdf2.pdf output.pdf
```

The downside: it drops the table of contents of the merged PDFs.


## ImageMagick (not recommended) {#mark1}

This works, but it turns every page into an image: quality drops a little, the resulting PDF gets much bigger and the text can no longer be selected. Usage (in ImageMagick 7 the command is `magick`):

```
convert -density 300x300 -quality 100 pdf1.pdf pdf2.pdf output.pdf
```

## Pdfjam  {#mark2}

[Pdfjam][pdfjam] is a set of small scripts to modify PDFs, but the only one we need here is pdfjam itself, the main one, which merges them.


[pdfjam]: https://github.com/pdfjam/pdfjam

### Installation

On Fedora it is a single package.

```
[sudo] dnf install  pdfjam
```

### Merging

Pass the PDFs to pdfjam as arguments, in the order they should appear, with `-o` before the output file.

```
pdfjam pdf1.pdf pdf2.pdf -o output.pdf
```
The downside: it drops the table of contents of the merged PDFs.



## Ghostscript {#mark3}
Ghostscript lets you view or print PostScript and PDF files, convert them to and from other formats and, among other things, merge PDFs. It usually comes preinstalled on Fedora; if not, it is in the `ghostscript` package.

### Merging
Being such a complete tool, there are many ways to do it. First, a few important parameters:

- -dBATCH: exit once the PDFs are processed. Without it, Ghostscript keeps running.
- -dNOPAUSE: process every page without pausing for user interaction.
- -q: do not print messages while running.
- -sDEVICE=pdfwrite: use the built-in PDF writer.
- -sOutputFile=output.pdf: the name of the merged PDF.


#### Merge several PDFs

```
gs -dBATCH -dNOPAUSE -q -sDEVICE=pdfwrite -sOutputFile=output.pdf pdf1.pdf pdf2.pdf
```

#### Merge several PDFs with light compression

```
gs -dBATCH -dNOPAUSE -q -sDEVICE=pdfwrite -dPDFSETTINGS=/prepress -sOutputFile=output.pdf pdf1.pdf pdf2.pdf
```


#### Merge several PDFs with heavy compression (check the result: quality loss may be visible)

```
gs -dBATCH -dNOPAUSE -q -sDEVICE=pdfwrite -dPDFSETTINGS=/default -dCompatibilityLevel=1.4 -dQUIET -dDetectDuplicateImages -dCompressFonts=true -r150 -sOutputFile=output.pdf pdf1.pdf pdf2.pdf
```

Sources: [stackoverflow][stackoverflow], [linux.com][linux]

[stackoverflow]: http://stackoverflow.com/questions/2507766/merge-convert-multiple-pdf-files-into-one-pdf
[linux]: https://www.linux.com/news/putting-together-pdf-files



# Libraries {#header2}

- [Python](#mark4)


## Python {#mark4}

In Python we can use the [pypdf][pypdf] library (the successor of PyPDF2, which is no longer maintained). The result has good quality and, in current versions, keeps the table of contents of each PDF.

[pypdf]: https://pypi.org/project/pypdf/

### Installation

```bash
pip install --user pypdf
```

#### Merge several PDFs


Usage (the last argument is the output PDF): `python3 concatena_pdf.py cover.pdf report.pdf output.pdf`

[Download the script][python]

```python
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
```

[python]: /code/concatena_pdf.py


# Online {#header3}

- [smallpdf](#mark5)


## Smallpdf {#mark5}

[Smallpdf][smallpdf] is a website that does many things with PDFs: merge, split and convert them to other formats. It works quite well, but it probably limits file size and the number of operations for free or anonymous users. Keep in mind that you are uploading your documents to a third party.


[smallpdf]: https://smallpdf.com/



# Summary {#header4}

tool | keeps the table of contents | output quality
-------|------|-------
pdfunite | &#10060; | &#10004;
ImageMagick | &#10060; | &#10060;
pdfjam | &#10060; | &#10004;
Ghostscript |  &#10004; |  &#10004;
pypdf | &#10004; | &#10004;
smallpdf | &#10060; | &#10004;


# Conclusion {#header5}

The best options are Ghostscript and pypdf, since they are the only ones that keep the table of contents after merging. The original tests are from 2016; I repeated the pdfunite and pypdf ones in 2026.


Sources: [0][0], [1][1]



[0]: https://web.archive.org/web/20170317103439/https://jamesmcdonald.id.au/it-tips/alternative-to-pdftk-under-fedora-21
[1]: https://blog.dbrgn.ch/2013/8/14/merge-multiple-pdfs/
