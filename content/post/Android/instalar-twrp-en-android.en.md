---
title: Install TWRP on Android
description: The process to install the TWRP recovery on Android is the following
date: 2016-01-26
slug: instalar-twrp-en-android
image: "/covers/android.png"
tags:
  - android
  - twrp
categories:
  - Android
---

The process to install the TWRP recovery on Android is the following:

# Requirements:
* The phone has at least **50%** battery.
* The device **drivers** are installed. [Download][drivers]
* **ADB Tools** are installed.
* **USB debugging** is enabled.
    ![usbdebbug.jpg](/images/usbdebbug.jpg)
* Recommended: the **bootloader** is unlocked.

[drivers]: http://developer.android.com/intl/es/sdk/win-usb.html


# Steps:

1. Look for the TWRP image for our device [here][devices]

2. Once we have found the page for our device and downloaded the image, reboot the device into bootloader mode. There are 2 ways to do it:

    1. With the command: `adb reboot bootloader`
    2. Power + Volume Down buttons


3. Check that fastboot detects the device with `fastboot devices`; if it does, install twrp

4. `fastboot flash recovery twrp-2.8.x.x-xxx.img`

5. Once it is installed, reboot the device and it is ready with twrp installed

6. `fastboot reboot`

In short:
```
adb reboot bootloader
fastboot flash recovery twrp-2.8.x.x-xxx.img
fastboot reboot
```

[devices]: https://twrp.me/Devices/


# Image downloads and official pages: (as of 22/01/2016)

Nexus 4: [Page][n4] [url][url4]

Nexus 9: [Page][n9] [url][url9]

Nexus 5X: [Page][n5x] [url][url5x]

[n4]: https://web.archive.org/web/20170710102431/https://twrp.me/devices/lgnexus4.html
[url4]: https://dl.twrp.me/mako/
[n9]: https://web.archive.org/web/20170710090549/https://twrp.me/devices/htcnexus9.html
[url9]: https://dl.twrp.me/flounder/
[n5x]: https://web.archive.org/web/20170710113402/https://twrp.me/devices/lgnexus5x.html
[url5x]: https://dl.twrp.me/bullhead/



Sources: [0][0] [1][1]

[0]: https://web.archive.org/web/20191016002252/https://androiding.how/how-to-install-twrp-recovery-via-fastboot/
[1]: https://getmovil.com/nexus/instalar-android-4-4-4/
