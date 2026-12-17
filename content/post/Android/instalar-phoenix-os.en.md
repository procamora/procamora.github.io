---
title: Install Phoenix OS on the Nexus 9
description: "Uso de adb"
date: 2016-01-19
slug: instalar-phoenix-os
image: "/covers/android.png"
tags:
  - phoenixos
  - nexus9
  - phoenix
  - adb
categories:
  - Android
---


#Requirements:
Have the device drivers installed

#Steps:

`adb reboot bootloader`

When installing Phoenix OS 1.0 on the Nexus 9 LTE I got this problem when running the install script
`./flash-all.sh`
```
sending 'system' (678746 KB)...
FAILED (remote: data length is too large)
finished. total time: 3.146s
```


Here are the steps I took to flash it manually:
run flash-all.bat up to the point where it fails

```bash
unzip Nexus9_flounder_jenkins_stable_11_2016-01-04_20-25.zip
fastboot flash system system.img
fastboot flash recovery recovery.img
fastboot flash cache cache.img
fastboot flash boot boot.img
fastboot flash userdata vendor.img # - looks like userdata should be vendor? - mine worked with userdata regardless
from tablet - select hboot
select factory reset
```


IMPORTANT: INSTALL THE PLAY STORE, THE APK TO DOWNLOAD IT IS IN DOWNLOADS
https://www.reddit.com/r/RemixOS/comments/40olez/install_google_play_services_on_remix_os_official/


Install gapps. The above did not work for me

http://opengapps.org/


https://web.archive.org/web/20230807154803/https://www.xda-developers.com/download-google-apps-gapps/




http://forum.xda-developers.com/nexus-9/help/factory-image-flash-t2929019/post56529332#post56529332
