---
title: Using Telegram on an Arduino WeMos
description: Install the *esp8266* board in the Arduino IDE to set up a WeMos board running a Telegram bot.
date: 2016-09-06
lastmod: 2026-12-17
slug: telegram-on-arduino-wemos
image: "/covers/programming.png"
tags:
  - wemos
  - arduino
  - telegram
  - telegrambot
  - esp8266
categories:
  - Programacion
---


## Introduction

Install the *esp8266* board in the Arduino IDE to set up a WeMos board running a Telegram bot.


## Prerequisites

The Arduino IDE. Distribution packages usually ship version 1.x; 2.x is on the official website (AppImage) or on Flathub.

- Linux:

```bash
#Fedora and derivatives
sudo dnf install arduino

#Debian and derivatives
sudo apt-get install arduino
```

- Others:

    - [Official Arduino website][arduino]

[arduino]: https://www.arduino.cc/en/software



## Installing the ESP8266 board

1. In the Arduino IDE, go to *File/Preferences* and add a new entry to the Additional Boards Manager URLs.

The URL to add is:

`https://arduino.esp8266.com/stable/package_esp8266com_index.json`

![preferences](/images/2017/preferencias.png)

>  You can add several URLs, separated by commas.


2. Install the new board: go to *Tools/Board/Boards Manager*, search for `esp8266` and install it.

![boards](/images/2017/placas.png)


3. Once installed, select the board and configure it.

```
Select the board: WeMos D1 R2 & mini (in current versions: LOLIN(WEMOS) D1 R2 & mini)

Upload Using:
Serial – Use USB port on board to upload flash
OTA – Use OTA to upload flash

CPU Frequency:
80MHz
160MHz

Flash Size:
4M (3M SPIFFS) – 3M File system size
4M (1M SPIFFS) – 1M File system size

Upload Speed:
921600 bps – recommend
```

![wemos](/images/2017/wemos.png)



## Installing the WeMos examples

1. Download the [WeMos examples repository][D1_mini_Examples] (as a zip).


2. Rename the zip to D1_mini_Examples.

3. In *Sketch/Include Library/Add .ZIP Library*, select it to import it, and it is ready to use.

![examples](/images/2017/ejemploswemos.png)

[D1_mini_Examples]: https://github.com/wemos/D1_mini_Examples



## Installing the Universal Telegram Bot Library


1. Download the [Universal Telegram Bot Library][telebot].

2. Add the library to the Arduino IDE and it is ready to use.


[telebot]: https://github.com/witnessmenow/Universal-Arduino-Telegram-Bot

#### IMPORTANT:

The default examples did not connect to the Wi-Fi properly: they call `WiFi.begin()` on every loop iteration, which restarts the connection attempt. Call it once and then wait until the status is `WL_CONNECTED`. In the code below, `bien()` is the right way and `mal()` the wrong one.

> The Wi-Fi credentials and the bot token go in `credentials.h`: do not commit that file to a repository (add it to `.gitignore`).

```c
void bien() {
  Serial.begin(115200);
  WiFi.begin(SSID_WIFI, PASS_WIFI);  // defined in credentials.h
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("WiFi conectado");
  Serial.println("IP address: ");
  Serial.println(WiFi.localIP());
}

void mal() {
  Serial.begin(115200);
  while (WiFi.begin(ssid, password) != WL_CONNECTED) {
    Serial.print(".");
    delay(500);
  }
  Serial.println("WiFi connected");
  Serial.println("IP address: ");
  IPAddress ip = WiFi.localIP();
  Serial.println(ip);
}
```
