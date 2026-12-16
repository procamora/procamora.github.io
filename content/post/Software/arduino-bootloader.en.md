---
title: Arduino burn bootloader
description: Sometimes you need to install or update the bootloader on an Arduino board; you can use an external programmer or another Arduino board as the programmer.
date: 2019-10-08
lastmod: 2026-12-17
slug: arduino-bootloader
image: "/covers/software.png"
tags:
  - arduino
  - bootloader
categories:
  - Software
---



# Introduction

Sometimes you need to install or update the bootloader on an Arduino board. You can use an external programmer or another Arduino board as the programmer.

The Arduino acting as the programmer is called the master, and the one getting the bootloader is the slave. The PC talks to the master over the board's serial port, and the master talks to the slave over SPI.


The process has two steps:

1. Program an Arduino to act as a programmer.
2. Wire the Arduinos together and burn the bootloader.


Here an Arduino Uno is the master and an Arduino Pro Mini is the slave.


# Program the master Arduino as ArduinoISP


To turn the master into a programmer, all you need is to upload the "Arduino as ISP" sketch:

1. Open the sketch:

        File > Examples > 11.ArduinoISP > ArduinoISP



1. Select the board the sketch will be uploaded to:

        Tools > Board > Arduino / Genuino Uno



1. Select the default programmer:

        Tools > Programmer > "AVRISP mkII"



1. Upload the sketch:

        Upload

Once the sketch is uploaded, wire the Arduinos as master and slave to burn the bootloader.



# Connect the Arduino Pro Mini as the slave

The connections use SPI, which on the Arduino Uno and the Arduino Pro Mini is on pins 10 to 13. The table shows how to wire them:


Master (Arduino Uno) | Slave (Arduino Pro Mini)
-----|-----
Pin 13 (SCK) | Pin 13 (SCK)
Pin 12 (MISO) | Pin 12 (MISO)
Pin 11 (MOSI) | Pin 11 (MOSI)
Pin 10 (SS) | Reset
5V | 5V
GND | GND



This is the wiring:


![Wiring](/images/2019/burn_bootloader.svg)



# Burn the bootloader

With everything wired, all that is left is to burn the bootloader:


1. Select the slave's board type:

        Tools > Board > Arduino Pro or Arduino Pro Mini

    And under `Tools > Processor`, your board's variant (5 V/16 MHz or 3.3 V/8 MHz): the bootloader and its settings (fuses) depend on it.



1. Select the programmer:

        Tools > Programmer > "Arduino as ISP"



1. Burn the bootloader:

        Tools > Burn Bootloader



The master's LEDs blink for a few seconds and then the process completes.



# Board to burn the bootloader on an ATmega328P


To burn the bootloader on a bare ATmega328P microcontroller, you can follow this schematic:


![Schematic](/images/2019/BurnBootloaderEsquematic.svg)

![PCB](/images/2019/BurnBootloaderPCB.png)



Sources (Spanish): [0][0]

[0]: https://www.luisllamas.es/usar-arduino-para-reprogramar-el-bootloader/
