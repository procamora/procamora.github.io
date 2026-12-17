---
title: Bluetooth headphones on Kali
description: 
date: 2016-02-23
lastmod: 2016-02-23
slug: cascos-bluetooth-en-kali
image: "/covers/linux.png"
tags:
  - bluetooth
  - kali
categories:
  - Linux
---



## First we install the library to manage bluetooth with pulseaudio

`sudo apt-get install pulseaudio-module-bluetooth` 

We start the bluetooth service

`/etc/init.d/bluetooth start`


photo pending


To be able to enable it in the settings, the module needs to be loaded
`sudo pactl load-module module-bluetooth-discover`


then we go to the sound settings and set the sound to come out of the headphones instead of the speaker

photo pending
