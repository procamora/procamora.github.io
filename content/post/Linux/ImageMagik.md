---
title: Modificar imágenes con ImageMagick
description: Convertir, redimensionar y reducir imágenes en lote desde la terminal con ImageMagick.
date: 2015-11-11
lastmod: 2026-12-17
slug: ImageMagik
image: "/covers/linux.png"
tags:
  - imagemagick
  - console
  - image
categories:
  - Linux
---


El comando `convert` de ImageMagick nos permite realizar distintos tipos de conversiones en una imagen. La opción `-resize` sirve para cambiar el tamaño. Veamos unos ejemplos sencillos:

```bash
convert elefante.jpg elefante.png
convert elefante.jpg -resize 640x480 elefantemini.jpg
convert elefante.jpg -resize 640x480 elefante.png
```

En el primer ejemplo hemos cambiado de formato, en el segundo de tamaño y en el tercero de formato y tamaño a la vez.

> En ImageMagick 7 el comando principal es `magick` (`magick elefante.jpg elefante.png`); `convert` sigue funcionando, pero está obsoleto. No hace falta `sudo`: basta con tener permiso de escritura en la carpeta.


## Reducir imágenes

Si tenemos muchas imágenes, en vez de escribir uno a uno sus nombres, lo mejor es meterlas todas en una misma carpeta, abrir una terminal dentro de ella y escribir:

```bash
convert "*.jpg" -resize 150x150 imagen%02d.png
```

> Con `"*.jpg"` le estamos diciendo al programa que tome como entrada todos los archivos que terminen en .jpg de ese directorio; con `imagen%02d.png`, que los archivos de salida serán png y su nombre estará formado por la palabra imagen seguida de un número de dos dígitos (imagen00, imagen01, imagen02…). Si tenemos más de 100, usaremos 3 dígitos: `%03d` en lugar de `%02d`.

Aunque le hayamos dicho que las reduzca todas a 150x150 píxeles, convert respeta siempre las proporciones de la imagen original (los 150 píxeles se aplican al lado mayor). Si queremos que la anchura sea siempre la misma y varíe la altura, escribimos solo el primer valor (`-resize 150`). Si queremos que la altura sea constante, escribimos el segundo valor precedido de x (`-resize x150`). Y si queremos que se ajuste exactamente al ancho y alto indicados, ignorando las proporciones, añadimos `!` (`-resize '150x150!'`, entre comillas para que el shell no lo interprete); si las proporciones no coinciden, la imagen se deformará.

Con muchas imágenes puede ser más rápido escribir:

```bash
convert "*.jpg[150x150]" imagen%02d.png
```

Así, en lugar de leer primero todas las imágenes y luego reducirlas, las va reduciendo según las lee, con lo que va más rápido y consume menos memoria.

También podemos reducir las imágenes en porcentaje: con `-resize 50%` las reducimos a la mitad.

Veamos otras opciones para reducir imágenes.

### thumbnail

Pensada para reducir imágenes muy grandes. Combina tres opciones: `-strip` elimina la información adicional que suelen llevar las fotos de las cámaras digitales y las imágenes tratadas con programas de retoque (metadatos EXIF, incluida a veces la ubicación GPS); `-sample` reduce la imagen varias veces; y `-resize` da el tamaño final. Por ejemplo:

```bash
convert "*.jpg" -thumbnail 150x150 imagen%02d.png
```

### scale

Es una versión simplificada de resize. Es más rápida y ligera, pero la imagen resultante puede perder algo de calidad.

```bash
convert "*.jpg" -scale 150x150 imagen%02d.png
```
