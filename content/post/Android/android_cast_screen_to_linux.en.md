---
title: Android cast screen to Linux
description: The scrcpy app displays and controls Android devices connected over USB, and it also supports control over TCP/IP. It does not need root access and it is cross-platform, running on Windows, Linux and macOS.
date: 2020-05-10
slug: "android_cast_screen_to_linux"
image: "/covers/android.png"
tags:
  - android
  - cast
  - windows
  - linux
  - screen
  - scrcpy
categories:
  - Android
---

The [scrcpy][scrcpy] app displays and controls Android devices connected over USB, and it also supports control over TCP/IP. It does not need root access and it is cross-platform, running on Windows, Linux and macOS.


Its features are:

- Lightweight (native, it only shows the device screen).
- Performance (30 ~ 60 fps).
- Quality (1920 × 1080 or more).
- Low latency (35 ~ 70ms).
- Fast startup (~ 1 second to show the first image).
- Non-intrusive (nothing is left installed on the device).



![android_cast](/images/2020/20200510_android_cast.png)



# Installation


Prerequisites:

- The Android device needs at least API 21 (Android 5.0).
- _adb_ debugging must be enabled on the device.


To install it on Fedora we can use the _snap_ package manager:


```bash
sudo snap install scrcpy
snap connections scrcpy
sudo snap connect scrcpy:network :network
sudo snap connect scrcpy:network-bind :network-bind
sudo snap install core
```

> On Ubuntu 20.04 it can already be installed from the official repository.



# Usage

A basic usage example would be:


```bash
scrcpy --max-size 1920 --max-fps 60 --fullscreen
```


## Rotation


The window can be rotated with:


```bash
scrcpy --rotation 1
```


The possible values are:

- 0: no rotation.
- 1: 90 degrees counterclockwise.
- 2: 180 degrees.
- 3: 90 degrees clockwise.



## Recording

The screen can be recorded while mirroring with:


```bash
scrcpy --record file.mp4
scrcpy --record file.mkv
```

To disable mirroring while recording:

```bash
scrcpy --no-display --record file.mp4
```


> Stop the recording with Ctrl+C
> Ctrl+C does not exit cleanly on Windows, so disconnect the device.



[scrcpy]: https://github.com/Genymobile/scrcpy
