---
title: markdown to pdf
description: Comparativa de conversores de markdown a pdf; el más personalizable es pandoc.
date: 2017-01-27
lastmod: 2026-12-17
slug: markdown-to-pdf
image: "/covers/software.png"
tags:
  - markdown
  - pdf
  - pandoc
  - gimli
  - linux
  - atom
  - markdownpad
  - cloudconvert
  - markdowntopdf
categories:
  - Software
---


# Introducción:

A la hora de crear un fichero pdf a través de un fichero markdown tenemos múltiples opciones, la más personalizable es *pandoc*, aunque otros conversores también son muy personalizables.

> **Nota (2026):** este artículo es de 2017. Desde entonces Atom se retiró (2022) y los repositorios de markdown-themeable-pdf y de wkhtmltopdf, en el que se apoya gimli, están archivados; gimli no se actualiza desde 2019. Pandoc sigue mantenido y es la opción que recomiendo; he actualizado sus comandos a pandoc 2 o posterior.

Tenemos distintos tipos de conversores de markdown a pdf:

- [Conversores por linea de comandos](#header1):
    - [pandoc](#mark0)
    - [gimli](#mark1)
- [Conversores con entorno gráfico](#header2):
    - [Atom](#mark2)
    - [Markdown Pad](#mark3)
- [Conversores Online](#header3):
    - [Cloudconvert](#mark5)
    - [Markdowntopdf](#mark6)
- [Resumen general](#header4)
- [Conclusion final](#header5)



> En pandoc 1 había que pasar `-S` (`--smart`) para que las comillas y los guiones largos salieran bien; desde pandoc 2 está activado por defecto.


# Conversores por linea de comandos {#header1}

- [pandoc](#mark0)
- [gimli](#mark1)

## Pandoc {#mark0}

[Pandoc][pandoc] es una herramienta que te permite a través de un fichero markdown generar otro con múltiples formatos, como por ejemplo PDF, HTML o DOCX. Los pasos a realizar son los siguientes:


[pandoc]: http://pandoc.org/MANUAL.html

### Paso 1: Instalación.

La instalación en Fedora es muy simple:

`dnf install pandoc texlive texlive-collection-langspanish`


### Paso 2: Añadir cabecera yaml al fichero markdown.

Una vez instalado pandoc mas todas las librerías necesarias de texlive con latex tendremos que añadir una cabecera yaml para indicarle a pandoc una serie de directrices a la hora de generar el pdf.

Los parámetros a tener en cuenta son:

- geometry: márgenes de la página.
- toc: con true, genera una tabla de contenidos.
- documentclass: clase de documento de LaTeX; `scrartcl` (KOMA-Script) queda visualmente mejor que la clase por defecto.

```yaml
---
title: Nombre de la practica
subtitle: Asignatura
author:
- nombre 1
- nombre 2
date: September 6, 2016
geometry: margin=1in
toc: true
documentclass:
- scrartcl
---
```

### Paso 3: Creación del fichero plantilla de latex para poner un pagina en blanco antes de la tabla de contenidos y después.

1. Generar la plantilla por defecto de latex, es recomendable generarla para que tenga la versión mas reciente usada por pandoc, la que yo uso es [esta][plantilla].

    `pandoc -D latex > plantilla.tex`


[plantilla]: /code/plantilla.tex

2. Modificar la plantilla, buscando donde se crea la tabla de contenido para añadir las paginas en blanco. [Fuente][fuente1].

    Buscar este texto

    ```latex
    $if(toc)$
    {
    $if(colorlinks)$
    \hypersetup{linkcolor=$if(toccolor)$$toccolor$$else$black$endif$}
    $endif$
    \setcounter{tocdepth}{$toc-depth$}
    \tableofcontents
    }
    ```

    Y le añadimos los dos **\newpage** para dejar la tabla de paginas en una pagina sola.

    ```latex
    $if(toc)$
    {
    \newpage
    $if(colorlinks)$
    \hypersetup{linkcolor=$if(toccolor)$$toccolor$$else$black$endif$}
    $endif$
    \setcounter{tocdepth}{$toc-depth$}
    \tableofcontents
    \newpage
    }
    ```

3. Latex dispone de 2 tags interesantes `\newpage` y `\pagebreak` que nos servirán para terminar de maquetar los texto como nosotros queramos, poniendo cualquiera de los 2 tags en el fichero markdown podremos introducir un final de pagina, por lo que si los ponemos antes de cada nuevo apartado, tendremos cada apartado en una pagina diferente. [Fuente][Fuente2]

[fuente1]: https://github.com/jgm/pandoc-templates/issues/221
[Fuente2]: http://stackoverflow.com/questions/16965490/pandoc-markdown-page-break

4. Añadir bibliografía: hay que crear un fichero de bibliografía con este formato:

Fichero bibliografia.bib:

```
@article{fenner2012a,
  title = {One-click science marketing},
  volume = {11},
  url = {http://dx.doi.org/10.1038/nmat3283},
  doi = {10.1038/nmat3283},
  number = {4},
  journal = {Nature Materials},
  publisher = {Nature Publishing Group},
  author = {Fenner, Martin},
  year = {2012},
  month = {mar},
  pages = {261-263}
}
```

Codigo del .md
```
This is a test2 [@fenner2012a].
```

Después se compila con: `pandoc --citeproc --bibliography=bibliografia.bib memoria.md -o memoria.pdf` (antes de pandoc 2.11 se usaba el filtro `pandoc-citeproc`).


### Paso 4: Generación del pdf.

Teniendo esa cabecera yaml en el fichero y generada la plantilla modificada para general el pdf con nuestro formato ya solo falta llamar al comando pandoc.

Los parámetros a tener en cuenta son:

- `--template`: la plantilla de LaTeX a usar (la del paso 3).

Otros parámetros interesantes:

- `--number-sections`: numera los apartados.

El comando final resultante seria:

```
pandoc --template=plantilla.tex memoria.md -o output.pdf
```


#### Opción 2:
En ocasiones el código a mostrar tiene lineas muy largas y pandoc no las parte adecuadamente, hay una opción para hacer que se corten las líneas de código pero tiene ciertas desventajas como son: no resalta el código y necesita el motor de `xelatex`

Para usar esta opción solo habría que añadir un nuevo parámetro a la cabecera, que sera `header-includes` quedando así la cabecera yaml:

```yaml
---
title: Recorrido de un paquete
subtitle: Redes de Comunicaciones
author:
    - Nombre Apellido
date: Enero 30, 2017
geometry: margin=1in
toc: true
documentclass:
    - scrartcl
header-includes:
    - \usepackage{xcolor}
    - \lstset{breaklines=true}
    - \lstset{basicstyle=\small\ttfamily}
    - \lstset{extendedchars=true}
    - \lstset{tabsize=2}
    - \lstset{columns=fixed}
    - \lstset{showstringspaces=false}
    - \lstset{frame=trbl}
    - \lstset{frameround=tttt}
    - \lstset{framesep=4pt}
    - \lstset{numbers=left}
    - \lstset{numberstyle=\tiny\ttfamily}
    - \lstset{postbreak=\raisebox{0ex}[0ex][0ex]{\ensuremath{\color{red}\hookrightarrow\space}}}
    - \lstset{keywordstyle=\color[rgb]{0.13,0.29,0.53}\bfseries}
    - \lstset{stringstyle=\color[rgb]{0.31,0.60,0.02}}
    - \lstset{commentstyle=\color[rgb]{0.56,0.35,0.01}\itshape}
    - \lstset{stepnumber=1}
    - \lstset{numbersep=5pt}
    - \lstset{backgroundcolor=\color[RGB]{248,248,248}}
    - \lstset{showspaces=false}
    - \lstset{showtabs=false}
    - \lstset{captionpos=b}
    - \lstset{breakatwhitespace=false} # esto hace que sea una linea son contar
    - \lstset{breakautoindent=true}
    - \lstset{escapeinside={\%*}{*)}}
    - \lstset{linewidth=\textwidth}
    - \lstset{basewidth=0.5em}
---
```

> Hay muchos mas parametros que podemos poner con lstset, aqui podemos ver el **listado con listings** muchos: [url][lstset]

Si no tenemos el motor de `xelatex` instalado tendremos que instalarlo antes de poder usar el comando:
[Fuente][fuente3]

[lstset]: https://es.wikibooks.org/wiki/Manual_de_LaTeX/Listados_de_c%C3%B3digo/Listados_con_listings
[fuente3]: http://mednis.info/wp/?p=63

```bash
[sudo] dnf install texlive texlive-latex texlive-xetex texlive-collection-latex texlive-collection-latexrecommended texlive-xetex-def texlive-collection-xetex 

# Instalar solo si es necesario
[sudo] dnf install texlive-collection-latexextra
```

El comando final resultante seria:

```
pandoc --template=plantilla.tex --listings --pdf-engine=xelatex memoria.md -o memoria.pdf
```


Portada | Indice | tabla de contenidos | resaltado de sintaxis | tablas markdown | Separar por pagina distintos apartados | Optimización del espacio | Corta lineas de código largas
-----|-----|-------|----|----|-----|------|-------
&#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004;


## Gimli {#mark1}

[Gimli][gimli] es una herramienta para convertir ficheros markdown en pdf, esta escrita en ruby. Su instalación se hace a través del instalador de paquetes de ruby `gem`. Trabaja convirtiendo el markdown a html a través de [github/markup][markup] y el html a pdf a través de  [wkhtmltopdf][wkhtmltopdf], por lo que gracias a wkhtmltopdf podremos hacer pdf con bastantes mejoras visuales.

[gimli]: https://github.com/walle/gimli
[markup]: https://github.com/github/markup
[wkhtmltopdf]: https://github.com/wkhtmltopdf/wkhtmltopdf


### Paso 1: Instalación.

En Fedora 24 viene instalado por defecto `gem`, así que la instalación es bastante simple:

`$ [sudo] gem install gimli`

### Paso 2: Generación del pdf.

Para generar un pdf con gimli, simplemente habría que usar el comando `gimli -f memoria.md` y generaría un fichero pdf con el mismo nombre aunque con extensión pdf, por defecto el fichero que genera es bastante feo estéticamente, pero le podemos añadir varias mejoras visuales a través de parámetros que enviamos a *wkhtmltopdf* directamente gracias al parámetro `-w`:

Gimli tiene un parámetro de configuración que es `-cover portada.md` que es para ponerle una portada al pdf resultante.

#### Parametros de wkhtmltopdf:

Todos estos parámetros tienen que pasarse a través del parámetro -w de gimli para que lleguen a wkhtmltopdf, por lo que el comando seria `gimli -f test.md -w 'PARÁMETROS'`

- Tabla de contenidos: tendremos que pasar el parámetro `--toc` para generar la tabla y con `--toc-header-text "Tabla de contenidos"` indicamos el nombre que tendra, quedando asi el comando resultante:

    ```
    gimli -f test.md -w '--toc --toc-header-text "Tabla de contenidos"'
    ```

- Pie de pagina con numero: tendremos que pasar el parámetro `--footer-right "[page]/[toPage]"`, aunque también podemos cambiar la posición del texto con: `--footer-left "[page]/[toPage]"` o `--footer-center "[page]/[toPage]"` quedando asi el comando resultante:

    ```
    gimli -f test.md -w '--footer-right "[page]/[toPage]"'
    ```


Como resultado final nos quedaría este comando para generar un pdf con tabla de contenidos mas pie de pagina con el numero

```
gimli -f test.md -cover portada.md -w '--toc --toc-header-text "Tabla de contenidos" --footer-right "[page]/[toPage]"'
```


Portada | Indice | tabla de contenidos | resaltado de sintaxis | tablas markdown | Separar por pagina distintos apartados | Optimización del espacio | Corta lineas de código largas
-----|-----|-------|----|----|-----|------|-------
&#10004;* | &#10060; | &#10004; | &#10004; | &#10004; | &#10060; | &#10004; | &#10004;

> \* Puede generar una portada pero tiene que estar hecha en markdown y no suelen quedar muy bien visualmente.

# Conversores con entorno gráfico {#header2}

- [Atom](#mark2)
- [Markdown Pad](#mark3)

## Atom {#mark2}

Atom por si mismo no tiene ningún conversor de markdown a pdf, pero tiene varios paquetes que desempeñan esa tarea con bastante calidad. El mas destacado es [markdown-themeable-pdf][themeable] que crea unos pdf con bastantes caracteristicas interesantes.

Una vez instalado con pulsar `ctrl-shift-E` o `botón derecho > Markdown to PDF` generaremos el pdf con el mismo nombre que el fichero.

Se puede modificar el css, el pie de pagina y la cabecera resultante, los ficheros a modificar serian:

- ~/.atom/markdown-themeable-pdf/styles.css
- ~/.atom/markdown-themeable-pdf/header.js
- ~/.atom/markdown-themeable-pdf/footer.js


Portada | Indice | tabla de contenidos | resaltado de sintaxis | tablas markdown | Separar por pagina distintos apartados | Optimización del espacio | Corta lineas de codigo largas
-----|-----|-------|----|----|-----|------|-------
&#10060; | &#10060; | &#10060; | &#10004; | &#10004; | &#10060; | &#10004; | &#10004;

[themeable]: https://github.com/cakebake/markdown-themeable-pdf


## Markdown Pad {#mark3}

Markdown Pad es el único de todos los conversores que salen aquí que funciona únicamente en Windows y que además es de pago, con una versión gratuita bastante limitada. No lo he llegado a probar, por eso no aparece en el resumen.


# Conversores Online {#header3}

Los conversores online están muy bien a la hora de generar un documento rápidamente, pero incorporan muchas menos características que el resto de conversores.

## Cloudconvert {#mark5}

[url][url_cloudconvert]

Portada | Indice | tabla de contenidos | resaltado de sintaxis | tablas markdown | Separar por pagina distintos apartados | Optimización del espacio | Corta lineas de código largas
-----|-----|-------|----|----|-----|------|-------
&#10060; | &#10004; | &#10060; | &#10004; | &#10004; | &#10060; | &#10060; | &#10060;

[url_cloudconvert]: https://cloudconvert.com/md-to-pdf


## Markdowntopdf {#mark6}


Portada | Indice | tabla de contenidos | resaltado de sintaxis | tablas markdown | Separar por pagina distintos apartados | Optimización del espacio | Corta lineas de código largas
-----|-----|-------|----|----|-----|------|-------
&#10060; | &#10060; | &#10060; | &#10060; | &#10004; | &#10060; | &#10004; | &#10004;

[markdowntopdf.com](http://www.markdowntopdf.com/)

# Resumen general {#header4}

Programa | Portada | Indice | tabla de contenidos | resaltado de sintaxis | tablas markdown | Separar por pagina distintos apartados | Optimización del espacio | Corta lineas de código largas
-----|-----|-------|----|----|-----|------|-------|--------
Pandoc | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004;
Gimli | &#10004;\* | &#10060; | &#10004; | &#10004; | &#10004; | &#10060; | &#10004; | &#10004;
Atom | &#10060; | &#10060; | &#10060; | &#10004; | &#10004; | &#10060; | &#10004; | &#10004;
Cloudconvert | &#10060; | &#10004; | &#10060; | &#10004; | &#10004; | &#10060; | &#10060; | &#10060;
Markdowntopdf | &#10060; | &#10060; | &#10060; | &#10060; | &#10004; | &#10060; | &#10004; | &#10004;

> \* Puede generar una portada pero tiene que estar hecha en markdown y no suelen quedar muy bien visualmente.



## Conclusión final {#header5}

Creo que en este caso la mejor opción es pandoc, ya que es el único que puede hacer todo con un mínimo esfuerzo, como por ejemplo la portada y la tabla de contenidos.
