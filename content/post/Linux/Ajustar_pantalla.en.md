---
title: Fix the screen in virtualbox
description: 
date: 2015-11-05
lastmod: 2015-11-05
slug: Ajustar_pantalla
image: "/covers/linux.png"
tags:
  - linux
  - virtualbox
categories:
  - Linux
---


To install the guest additions on a machine installed in virtualbox, run

`sudo apt-get install virtualbox-ose-guest-x11`


> In the latest versions of debian (jessie and sid) they were not in the repositories; I guess it was because at that time they were development branches

> **jessie** -> testing

> **sid** -> unstable
