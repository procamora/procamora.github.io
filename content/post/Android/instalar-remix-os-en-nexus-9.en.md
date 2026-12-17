---
title: Install Remix OS on the Nexus 9
description: Instructions to install the Remix OS 1.5 ROM on a Nexus 9
date: 2016-01-27
lastmod: 2016-01-27
slug: instalar-remix-os-en-nexus-9
image: "/covers/android.png"
tags:
  - nexus9
  - remix
  - remixos
  - twrp
categories:
  - Android
---

Instructions to install the Remix OS 1.5 ROM on a Nexus 9

#Requirements:
* The device has at least **50%** battery.
* The **bootloader** is unlocked.
* **twrp** is installed; if it is not, install it.
(link to where I explain how to install it).
* **Android 5.0.1** (not sure if it is needed).


#Steps:
1. Download the ROM zip from: [download][rom]

2. With twrp, do an advanced wipe of:
    * Dalvik Cache
    * System
    * Data
    * Cache

    ![wipe.jpg](/images/wipe.jpg)


3. Put the ROM zip in the internal storage of the device

    `mv chroma_mako-2016-01-18.zip /media/nexus9/Internal Storage/`

4. Install the zip with twrp
    ![installrom.jpg](/images/installrom.jpg)
    ![install_rom.jpg](/images/install_rom.jpg)

5. Install gapps

    photo pending

6. Do a wipe (not sure if it is needed)

7. Reboot the device and wait about 5-10 min for it to boot properly



[rom]: https://www.androidfilehost.com/?fid=24369303960687942

http://forum.xda-developers.com/nexus-9/development/5-1-1r6-resurrection-remix-unofficial-t3157330
