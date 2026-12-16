---
title: Restoring a disk with Clonezilla
description: In this example we restore the image of the disk **sda** stored on the disk **sdb**.
date: 2018-02-16
lastmod: 2026-12-17
slug: restore-disk-with-clonezilla
image: "/covers/software.png"
tags:
  - clonezilla
  - linux
  - backup
categories:
  - Software
---


# Introduction

- [Initial setup](#header0)
- [Restoring the disk](#header1)


In this example we restore the image of the disk **sda** stored on the disk **sdb**.

> **Careful:** restoring completely overwrites the target disk (**sda**). Double-check which disk you choose before confirming.


# Initial setup {#header0}

First choose the language and keyboard. Then you can start Clonezilla in graphical mode, or in console mode to type the command directly. Here we use the graphical mode with **Start_Clonezilla**.

![1][Restaurar1]


Most of the time we use **device-image**, since we want to restore an image from a directory to a disk.

![1][Restaurar2]


Choose how to reach the disk that holds the image; here it is **local_dev**, a local disk.

![1][Restaurar3]


Now connect the disk if it is not connected yet, and press **Enter** so it scans the available disks.

![1][Restaurar4]


Here we see the available disks:

- **sda**: the disk we want to restore the image to
- **sdb**: the disk that holds the image of sda

![1][Restaurar5]


Here we see every available partition. Pick the one that holds the image, since it will be mounted so the directories can be accessed; here **sdb1**.

![1][Restaurar6]


Choose the directory that holds the image, here the root, and select **Done**. It asks you to press **Enter** to confirm.

![1][Restaurar9]


# Restoring the disk {#header1}

Select **restoredisk**, since we want to restore an image.

![1][Restaurar10]


It lists the images available in the directory chosen earlier. Here there is only one, so we pick it.

![1][Restaurar11]


Choose the disk to restore. The disk mounted earlier, which holds the copy, never shows up here; in this case the disk to restore is **sda**.

![1][Restaurar12]


Next come some basic settings. I recommend leaving them all at their defaults. The default is **Yes, check the image before restoring**, which checks the image's integrity before restoring it.

![1][Restaurar13]


Choose **poweroff** so the machine shuts down when it finishes, since it takes a long time and you will probably not be around.

![1][Restaurar14]


It shows the command it is about to run, in case you want to automate the whole process next time, and asks you to press **Enter** to confirm.

![1][Restaurar15]


It checks the image, if you left that option on as it is by default.

![1][Restaurar16]


It shows what it will do and asks for confirmation twice.

![1][Restaurar17]


The image stored on **sdb** is restored over each partition of **sda**.

![1][Restaurar18]


[Restaurar1]: /images/2018/ClonezillaRestaurar/1_ClonezillaRestaurar.png
[Restaurar2]: /images/2018/ClonezillaRestaurar/2_ClonezillaRestaurar.png
[Restaurar3]: /images/2018/ClonezillaRestaurar/3_ClonezillaRestaurar.png
[Restaurar4]: /images/2018/ClonezillaRestaurar/4_ClonezillaRestaurar.png
[Restaurar5]: /images/2018/ClonezillaRestaurar/5_ClonezillaRestaurar.png
[Restaurar6]: /images/2018/ClonezillaRestaurar/6_ClonezillaRestaurar.png
[Restaurar9]: /images/2018/ClonezillaRestaurar/9_ClonezillaRestaurar.png
[Restaurar10]: /images/2018/ClonezillaRestaurar/10_ClonezillaRestaurar.png
[Restaurar11]: /images/2018/ClonezillaRestaurar/11_ClonezillaRestaurar.png
[Restaurar12]: /images/2018/ClonezillaRestaurar/12_ClonezillaRestaurar.png
[Restaurar13]: /images/2018/ClonezillaRestaurar/13_ClonezillaRestaurar.png
[Restaurar14]: /images/2018/ClonezillaRestaurar/14_ClonezillaRestaurar.png
[Restaurar15]: /images/2018/ClonezillaRestaurar/15_ClonezillaRestaurar.png
[Restaurar16]: /images/2018/ClonezillaRestaurar/16_ClonezillaRestaurar.png
[Restaurar17]: /images/2018/ClonezillaRestaurar/17_ClonezillaRestaurar.png
[Restaurar18]: /images/2018/ClonezillaRestaurar/18_ClonezillaRestaurar.png
