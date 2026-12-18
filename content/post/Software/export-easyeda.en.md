---
title: Export EasyEda
description: Here we will explain how to export the schematic and the PCB as images; if they will be used to make a PCB it will be necessary to mirror the image, which is not covered here for now.
date: 2019-10-30
lastmod: 2019-10-30
slug: export-easyeda
image: "/covers/software.png"
tags:
  - easyeda
  - svg
  - png
  - pdf
categories:
  - Software
---

Here we will explain how to export the schematic and the PCB as images; if they will be used to make a PCB it will be necessary to mirror the image, which is not covered here for now.


# Export the Schematic

To export the schematic it can be done in SVG format as follows:


File > Export > SVG > Export


Once it is available locally, it can be converted to PDF format if desired using Inkscape, as follows:


```bash
inkscape --file=Schematic.svg --export-area-drawing --without-gui --export-pdf=Schematic.pdf
```

It can also be converted to PNG format, raising the DPI to improve the quality, as follows:

```bash
inkscape -f=Schematic.svg --export-area-drawing --without-gui --export-png=Schematic.png \
--export-dpi=800
```


# Export the PCB


When exporting the PCB, if we try to export it in SVG format we will get a completely black image; I do not know the reason, so it will have to be exported in PDF format to keep a good quality.


File > Export > PDF

Here a configuration has to be set before exporting, which is the following:

- Graphics: Full Graphics
- Type: Merged layer
- Color: Full Color


[jtable caption="This is caption" th="0"]
Layers,Export
Top layer,Yes
Bottom layer,Yes
Top silkscreen layer,Yes
Bottom silkscreen layer,Yes
Board outline,Yes
Multi-Layer,Yes
Hole,Yes
[/jtable]



Once it is in PDF format it can be converted to PNG format in the following ways:


```bash
inkscape -f=Schematic.pdf --export-area-drawing --without-gui --export-png=Schematic.png \
--export-dpi=800

convert -density 800 Schematic.pdf Schematic.png
```
