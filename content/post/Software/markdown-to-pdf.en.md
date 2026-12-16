---
title: Markdown to PDF
description: A comparison of markdown to PDF converters; the most customizable one is pandoc.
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


# Introduction

There are many ways to turn a markdown file into a PDF. The most customizable is *pandoc*, although other converters can be customized quite a lot too.

> **Note (2026):** this article is from 2017. Since then Atom has been retired (2022), and the repositories of markdown-themeable-pdf and of wkhtmltopdf, which gimli relies on, have been archived; gimli has not been updated since 2019. Pandoc is still maintained and is the option I recommend; I have updated its commands to pandoc 2 or later.

There are several kinds of markdown to PDF converters:

- [Command line converters](#header1):
    - [pandoc](#mark0)
    - [gimli](#mark1)
- [Graphical converters](#header2):
    - [Atom](#mark2)
    - [Markdown Pad](#mark3)
- [Online converters](#header3):
    - [Cloudconvert](#mark5)
    - [Markdowntopdf](#mark6)
- [Summary](#header4)
- [Conclusion](#header5)



> In pandoc 1 you had to pass `-S` (`--smart`) for quotes and dashes to come out right; since pandoc 2 it is on by default.


# Command line converters {#header1}

- [pandoc](#mark0)
- [gimli](#mark1)

## Pandoc {#mark0}

[Pandoc][pandoc] turns a markdown file into many other formats, such as PDF, HTML or DOCX. The steps are:

[pandoc]: http://pandoc.org/MANUAL.html

### Step 1: Installation

On Fedora it is very simple:

`dnf install pandoc texlive texlive-collection-langspanish`


### Step 2: Add a YAML header to the markdown file

With pandoc and the LaTeX packages installed, add a YAML header to tell pandoc how to build the PDF.

The parameters to keep in mind are:

- geometry: page margins.
- toc: true generates a table of contents.
- documentclass: the LaTeX document class; `scrartcl` (KOMA-Script) looks better than the default class.

```yaml
---
title: Assignment title
subtitle: Course
author:
- name 1
- name 2
date: September 6, 2016
geometry: margin=1in
toc: true
documentclass:
- scrartcl
---
```

### Step 3: Create a LaTeX template that adds a blank page before and after the table of contents

1. Generate the default LaTeX template. It is best to generate it yourself so it matches your pandoc version; [this][plantilla] is the one I use.

    `pandoc -D latex > plantilla.tex`


[plantilla]: /code/plantilla.tex

2. Edit the template: find where the table of contents is created and add the blank pages. [Source][fuente1].

    Find this text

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

    And add the two **\newpage** so the table of contents sits on a page of its own.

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

3. LaTeX has two useful commands, `\newpage` and `\pagebreak`, to finish laying out the text: put either of them in the markdown file to insert a page break. If you put one before each section, every section starts on a new page. [Source][Fuente2]

[fuente1]: https://github.com/jgm/pandoc-templates/issues/221
[Fuente2]: http://stackoverflow.com/questions/16965490/pandoc-markdown-page-break

4. Add a bibliography: create a bibliography file with this format:

bibliografia.bib file:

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

In the .md file:
```
This is a test2 [@fenner2012a].
```

Then build it with: `pandoc --citeproc --bibliography=bibliografia.bib memoria.md -o memoria.pdf` (before pandoc 2.11 this was the `pandoc-citeproc` filter).


### Step 4: Generate the PDF

With the YAML header in the file and the modified template ready, all that is left is to run pandoc.

The parameters to keep in mind are:

- `--template`: the LaTeX template to use (the one from step 3).

Other useful parameters:

- `--number-sections`: numbers the sections.

The final command is:

```
pandoc --template=plantilla.tex memoria.md -o output.pdf
```


#### Option 2:
Sometimes code blocks have very long lines that pandoc does not wrap properly. There is an option to wrap code lines, with some drawbacks: no syntax highlighting, and it needs the `xelatex` engine.

To use it, add a `header-includes` parameter to the YAML header:

```yaml
---
title: The journey of a packet
subtitle: Communication Networks
author:
    - First Last
date: January 30, 2017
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
    - \lstset{breakatwhitespace=false} # do not break only at whitespace
    - \lstset{breakautoindent=true}
    - \lstset{escapeinside={\%*}{*)}}
    - \lstset{linewidth=\textwidth}
    - \lstset{basewidth=0.5em}
---
```

> There are many more lstset parameters; you can see them in the **listings** documentation (Spanish): [url][lstset]

If the `xelatex` engine is not installed, install it before running the command:
[Source][fuente3]

[lstset]: https://es.wikibooks.org/wiki/Manual_de_LaTeX/Listados_de_c%C3%B3digo/Listados_con_listings
[fuente3]: http://mednis.info/wp/?p=63

```bash
[sudo] dnf install texlive texlive-latex texlive-xetex texlive-collection-latex texlive-collection-latexrecommended texlive-xetex-def texlive-collection-xetex 

# Install only if needed
[sudo] dnf install texlive-collection-latexextra
```

The final command is:

```
pandoc --template=plantilla.tex --listings --pdf-engine=xelatex memoria.md -o memoria.pdf
```


Cover | Index | Table of contents | Syntax highlighting | Markdown tables | Page break per section | Space usage | Wraps long code lines
-----|-----|-------|----|----|-----|------|-------
&#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004;


## Gimli {#mark1}

[Gimli][gimli] converts markdown files to PDF and is written in Ruby. It is installed with Ruby's package manager, `gem`. It turns the markdown into HTML with [github/markup][markup] and the HTML into PDF with [wkhtmltopdf][wkhtmltopdf], which gives quite a few visual options.

[gimli]: https://github.com/walle/gimli
[markup]: https://github.com/github/markup
[wkhtmltopdf]: https://github.com/wkhtmltopdf/wkhtmltopdf


### Step 1: Installation

Fedora 24 shipped `gem` by default, so installation is simple:

`$ [sudo] gem install gimli`

### Step 2: Generate the PDF

To generate a PDF, run `gimli -f memoria.md`; it creates a file with the same name and a .pdf extension. The default output is rather ugly, but you can improve it with parameters passed straight to *wkhtmltopdf* through `-w`.

Gimli also has a `-cover cover.md` option to add a cover page to the PDF.

#### wkhtmltopdf parameters

All of these have to go through gimli's -w parameter to reach wkhtmltopdf, so the command is `gimli -f test.md -w 'PARAMETERS'`

- Table of contents: `--toc` generates it and `--toc-header-text "Table of contents"` sets its title:

    ```
    gimli -f test.md -w '--toc --toc-header-text "Table of contents"'
    ```

- Page numbers in the footer: `--footer-right "[page]/[toPage]"`; you can also move it with `--footer-left "[page]/[toPage]"` or `--footer-center "[page]/[toPage]"`:

    ```
    gimli -f test.md -w '--footer-right "[page]/[toPage]"'
    ```


The final command, with a table of contents and page numbers in the footer:

```
gimli -f test.md -cover cover.md -w '--toc --toc-header-text "Table of contents" --footer-right "[page]/[toPage]"'
```


Cover | Index | Table of contents | Syntax highlighting | Markdown tables | Page break per section | Space usage | Wraps long code lines
-----|-----|-------|----|----|-----|------|-------
&#10004;* | &#10060; | &#10004; | &#10004; | &#10004; | &#10060; | &#10004; | &#10004;

> \* It can add a cover page, but it has to be written in markdown and usually does not look great.

# Graphical converters {#header2}

- [Atom](#mark2)
- [Markdown Pad](#mark3)

## Atom {#mark2}

Atom has no markdown to PDF converter of its own, but several packages do the job quite well. The best one is [markdown-themeable-pdf][themeable], which produces PDFs with quite a few interesting features.

Once installed, press `ctrl-shift-E` or `right click > Markdown to PDF` to generate a PDF with the same name as the file.

You can change the CSS, the footer and the header by editing:

- ~/.atom/markdown-themeable-pdf/styles.css
- ~/.atom/markdown-themeable-pdf/header.js
- ~/.atom/markdown-themeable-pdf/footer.js

Cover | Index | Table of contents | Syntax highlighting | Markdown tables | Page break per section | Space usage | Wraps long code lines
-----|-----|-------|----|----|-----|------|-------
&#10060; | &#10060; | &#10060; | &#10004; | &#10004; | &#10060; | &#10004; | &#10004;

[themeable]: https://github.com/cakebake/markdown-themeable-pdf


## Markdown Pad {#mark3}

Markdown Pad is the only converter here that only runs on Windows, and it is paid, with a rather limited free version. I never got to test it, so it is not in the summary.


# Online converters {#header3}

Online converters are great for generating a document quickly, but they have far fewer features than the others. Keep in mind that you are uploading your document to a third party.

## Cloudconvert {#mark5}

[url][url_cloudconvert]

Cover | Index | Table of contents | Syntax highlighting | Markdown tables | Page break per section | Space usage | Wraps long code lines
-----|-----|-------|----|----|-----|------|-------
&#10060; | &#10004; | &#10060; | &#10004; | &#10004; | &#10060; | &#10060; | &#10060;

[url_cloudconvert]: https://cloudconvert.com/md-to-pdf


## Markdowntopdf {#mark6}


Cover | Index | Table of contents | Syntax highlighting | Markdown tables | Page break per section | Space usage | Wraps long code lines
-----|-----|-------|----|----|-----|------|-------
&#10060; | &#10060; | &#10060; | &#10060; | &#10004; | &#10060; | &#10004; | &#10004;

[markdowntopdf.com](http://www.markdowntopdf.com/)

# Summary {#header4}

Tool | Cover | Index | Table of contents | Syntax highlighting | Markdown tables | Page break per section | Space usage | Wraps long code lines
-----|-----|-------|----|----|-----|------|-------|--------
Pandoc | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004; | &#10004;
Gimli | &#10004;\* | &#10060; | &#10004; | &#10004; | &#10004; | &#10060; | &#10004; | &#10004;
Atom | &#10060; | &#10060; | &#10060; | &#10004; | &#10004; | &#10060; | &#10004; | &#10004;
Cloudconvert | &#10060; | &#10004; | &#10060; | &#10004; | &#10004; | &#10060; | &#10060; | &#10060;
Markdowntopdf | &#10060; | &#10060; | &#10060; | &#10060; | &#10004; | &#10060; | &#10004; | &#10004;

> \* It can add a cover page, but it has to be written in markdown and usually does not look great.



## Conclusion {#header5}

I think pandoc is the best option here, since it is the only one that does everything with minimal effort, such as the cover page and the table of contents.
