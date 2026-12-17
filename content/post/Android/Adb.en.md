---
title: Basic adb and fastboot commands
description: adb and fastboot commands to manage an Android phone from Linux, unlock the bootloader and flash factory images without losing data
date: 2015-09-09T11:11:00
lastmod: 2026-12-17
slug: "Uso-de-adb"
image: "/covers/android.png"
tags:
  - android
  - adb
  - linux
  - consola
  - fastboot
categories:
  - Android
---

In this post we will see the most useful `adb` and `fastboot` commands to manage an Android phone
from Linux:

- **adb** (Android Debug Bridge): talks to the phone while Android is running, to open a shell,
  copy files, install apps or read the logs.
- **fastboot**: talks to the bootloader, that is, to the phone in fastboot mode with Android not
  running, and is used to unlock it and flash partitions.

## Installation and connection

```bash
sudo dnf install android-tools    # Fedora
sudo apt install adb fastboot     # Debian/Ubuntu
```

On the phone we have to enable the developer options (tap 7 times on the build number in
Settings > About phone) and, inside them, **USB debugging**. When it is plugged in by USB the
phone asks us to accept the computer's key:

```bash
adb devices
```

If it shows `unauthorized`, the key has not been accepted on the phone yet, and if it shows
`no permissions`, the udev rules are missing; on Debian/Ubuntu they come with the
`android-sdk-platform-tools-common` package.

## adb

| Command | What for |
|---|---|
| `adb shell` | Shell on the phone |
| `adb push fichero /sdcard/` | Copy a file to the phone |
| `adb pull /sdcard/DCIM/ .` | Copy from the phone to the computer |
| `adb install -r app.apk` | Install or update an app |
| `adb logcat` | Follow the system logs |
| `adb exec-out screencap -p > captura.png` | Take a screenshot |
| `adb shell pm list packages` | List the installed apps |
| `adb shell pm uninstall --user 0 PACKAGE` | Uninstall a system app for our user, without root |

The last one is useful to remove the apps preinstalled by the manufacturer. It does not delete the
APK from the system partition, so it can be restored with
`adb shell cmd package install-existing PACKAGE`.

Since Android 11 we can also connect over Wi-Fi without a cable, by enabling **wireless
debugging** and using the pairing code the phone shows:

```bash
adb pair HOST:PORT
adb connect HOST:PORT
```

## Boot modes

```bash
adb reboot bootloader     # Android -> fastboot
adb reboot recovery       # Android -> recovery
fastboot reboot           # fastboot -> Android
fastboot reboot bootloader
fastboot devices
```

## Unlocking the bootloader

To flash a ROM or a recovery other than the stock one, the bootloader has to be unlocked. First
enable **OEM unlocking** in the developer options:

```bash
fastboot flashing unlock    # current devices
fastboot oem unlock         # older devices
```

Unlocking **wipes all the data** on the phone. Also, with the bootloader unlocked anyone with
physical access can flash another system and bypass verified boot, so if we go back to the stock
ROM it is worth locking it again with `fastboot flashing lock`. Locking it with an unofficial ROM
can leave the phone unable to boot.

## Flashing a factory image

The factory images for Pixel phones include a `flash-all.sh` script that flashes the bootloader,
radio and system. By default it calls `fastboot -w update`, and `-w` **wipes the data**: if we
want to update or repair the system and keep the data, we just remove `-w` from the script before
running it.

We can also flash or boot single partitions:

```bash
fastboot flash boot boot.img
fastboot boot recovery.img    # boots the image once, without flashing it
```

`fastboot boot` is useful to try a recovery such as TWRP without replacing the stock one.
