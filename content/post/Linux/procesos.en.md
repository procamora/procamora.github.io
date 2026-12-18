---
title: Kill processes by id
description: 
date: 2015-10-04
lastmod: 2015-10-04
slug: procesos
image: "/covers/linux.png"
tags:
  - process
  - ps
  - kill
categories:
  - Linux
---


###### Show processes
`ps -A`


###### Kill a process by pid
`sudo kill 'pid'`
> there are different numbers to send the process when killing it, 1..9


###### Kill processes by name
`sudo killall php`


###### Kill from the graphical environment
`sudo xkill`
