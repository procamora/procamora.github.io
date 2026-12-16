---
title: Editing images with ImageMagick
description: Convert, resize and shrink images in bulk from the terminal with ImageMagick.
date: 2015-11-11
lastmod: 2026-12-17
slug: imagemagick
image: "/covers/linux.png"
tags:
  - imagemagick
  - console
  - image
categories:
  - Linux
---


ImageMagick's `convert` command does all sorts of conversions on an image. The `-resize` option changes its size. Some simple examples:

```bash
convert elephant.jpg elephant.png
convert elephant.jpg -resize 640x480 elephant_small.jpg
convert elephant.jpg -resize 640x480 elephant.png
```

The first example changes the format, the second the size, and the third both at once.

> In ImageMagick 7 the main command is `magick` (`magick elephant.jpg elephant.png`); `convert` still works but is deprecated. You do not need `sudo`: write permission on the folder is enough.


## Shrinking images

With many images, rather than typing each name, put them all in one folder, open a terminal in it and run:

```bash
convert "*.jpg" -resize 150x150 image%02d.png
```

> `"*.jpg"` tells it to take every file ending in .jpg in that directory as input; `image%02d.png` means the output files are PNG and named image followed by a two-digit number (image00, image01, image02…). With more than 100 files, use 3 digits: `%03d` instead of `%02d`.

Even though we asked for 150x150 pixels, convert always keeps the original aspect ratio (the 150 pixels apply to the longer side). To keep the width fixed and let the height vary, give only the first value (`-resize 150`). To keep the height fixed, give the second value preceded by x (`-resize x150`). To force exactly that width and height, ignoring the aspect ratio, add `!` (`-resize '150x150!'`, quoted so the shell does not interpret it); if the proportions do not match, the image will be distorted.

With many images it can be faster to write:

```bash
convert "*.jpg[150x150]" image%02d.png
```

Instead of reading every image first and then shrinking them, it shrinks each one as it reads it, which is faster and uses less memory.

You can also shrink images by a percentage: `-resize 50%` halves them.

Some other ways to shrink images:

### thumbnail

Meant for very large images. It combines three options: `-strip` removes the extra information that digital camera photos and images from photo editors usually carry (EXIF metadata, sometimes including the GPS location); `-sample` shrinks the image in several steps; and `-resize` sets the final size. For example:

```bash
convert "*.jpg" -thumbnail 150x150 image%02d.png
```

### scale

A simplified version of resize. It is faster and lighter, but the result may lose some quality.

```bash
convert "*.jpg" -scale 150x150 image%02d.png
```
