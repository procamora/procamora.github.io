---
title: Using steganography
description: 
date: 2015-09-12
lastmod: 2015-09-12
slug: estenagrogafia_windows
image: "/covers/windows.png"
tags:
  - windows
  - estenagrogafia
categories:
  - Windows
---


`copy /B file1+file2+fileN newFile`


Steps:
===========================

1) The guy in the video created the folder "X" on drive C: (this just makes the process easier)

2) Then he copied into that folder the files he really wants to share, and also the image that will only act as a front

3) Select the "important files" and compress them into an archive with a short name (to keep things simple). The guy named it "X", but he could have called it "DOG", "CAT", etc.
You can use any compressor, WinRAR or WinZip, to create the archive.
4) Now use the command line: press START > RUN.
Then type CMD and press ENTER.
You will get a window with a black background, where:
A) type: `CD\X` and press ENTER (to enter the folder with the files)
B) type COPY /B [image file name.extension] + [archive file name.extension] [destination file name.JPG extension]

As in the video:
`COPY /B cow.jpg + x.7z secretcow.jpg`

And that's it!
When you open secretcow.jpg normally, the first thing found is the image file header, so it opens the image.

But if you open it with the 7-Zip File Manager (7-Zip is required to get the hidden files out) you can open SECRETCOW.jpg and you will see the files inside the archive.

Extract them and you are done.

>Note: it works not only with JPG but also with GIF files (I have tried it), and it may work with other file types too.
