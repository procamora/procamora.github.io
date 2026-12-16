---
title: Cloning a disk with Clonezilla
description: In this example we back up the disk **sda** to the root directory of the disk **sdb**.
date: 2018-02-16
lastmod: 2026-12-17
slug: clone-disk-with-clonezilla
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
- [Cloning the disk](#header1)


In this example we back up the disk **sda** to the root directory of the disk **sdb**.


# Initial setup {#header0}

First choose the language and keyboard. Then you can start Clonezilla in graphical mode, or in console mode to type the command directly. Here we use the graphical mode with **Start_Clonezilla**.

![1][Clonar1]


Most of the time we use **device-image**, since we want to copy the physical disk into a directory on another disk.

![1][Clonar2]


Choose how to reach the disk where the copy will be stored; here it is **local_dev**, a local disk.

![1][Clonar4]


Now connect the disk if it is not connected yet, and press **Enter** so it scans the available disks.

![1][Clonar5]


Here we see the available disks:

- **sda**: the disk we want to clone
- **sdb**: the disk where we will store the copy of sda


![1][Clonar6]


Here we see every available partition. Pick the one where the copy will be stored, since it will be mounted so the directories can be accessed; here **sdb1**.


![1][Clonar7]


Choose the directory for the copy, here the root, and select **Done**.


![1][Clonar8]


It asks you to press **Enter** to confirm.


![1][Clonar9]


# Cloning the disk {#header1}

Now choose the mode. I use **Beginner**, which is more than enough to clone disks.

![1][Clonar10]


Select **savedisk**, since we want to clone the whole disk, not a partition.


![1][Clonar11]


Enter the name of the backup. A structure such as *YY-MM-DD-OS-NAME* makes it easier to find backups later.

![1][Clonar12]


Choose the disk to clone. The disk mounted earlier for the copy never shows up here; in this case the disk to clone is **sda**.


![1][Clonar13]


Next come some basic settings. I recommend leaving them all at their defaults. The default is **-sfsck**, which skips checking and repairing the source file system before copying it.

![1][Clonar14]


Then it asks whether to check that the saved image can be restored. The recommended option is **Yes, check the saved image**.

![1][Clonar15]


Choose **poweroff** so the machine shuts down when it finishes, since it takes a long time and you will probably not be around.

![1][Clonar16]


It shows the command it is about to run, in case you want to automate the whole process next time.

![1][Clonar17]


It shows what it will do and asks for confirmation before making the copy.

![1][Clonar18]


Each partition of **sda** is cloned into a folder on **sdb**, and the machine shuts down at the end.

![1][Clonar19]


[Clonar1]: /images/2018/ClonezillaClonar/1_ClonezillaClonar.png
[Clonar2]: /images/2018/ClonezillaClonar/2_ClonezillaClonar.png
[Clonar4]: /images/2018/ClonezillaClonar/4_ClonezillaClonar.png
[Clonar5]: /images/2018/ClonezillaClonar/5_ClonezillaClonar.png
[Clonar6]: /images/2018/ClonezillaClonar/6_ClonezillaClonar.png
[Clonar7]: /images/2018/ClonezillaClonar/7_ClonezillaClonar.png
[Clonar8]: /images/2018/ClonezillaClonar/8_ClonezillaClonar.png
[Clonar9]: /images/2018/ClonezillaClonar/9_ClonezillaClonar.png
[Clonar10]: /images/2018/ClonezillaClonar/10_ClonezillaClonar.png
[Clonar11]: /images/2018/ClonezillaClonar/11_ClonezillaClonar.png
[Clonar12]: /images/2018/ClonezillaClonar/12_ClonezillaClonar.png
[Clonar13]: /images/2018/ClonezillaClonar/13_ClonezillaClonar.png
[Clonar14]: /images/2018/ClonezillaClonar/14_ClonezillaClonar.png
[Clonar15]: /images/2018/ClonezillaClonar/15_ClonezillaClonar.png
[Clonar16]: /images/2018/ClonezillaClonar/16_ClonezillaClonar.png
[Clonar17]: /images/2018/ClonezillaClonar/17_ClonezillaClonar.png
[Clonar18]: /images/2018/ClonezillaClonar/18_ClonezillaClonar.png
[Clonar19]: /images/2018/ClonezillaClonar/19_ClonezillaClonar.png
