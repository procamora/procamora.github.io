---
title: Create a chat with netcat
description: 
date: 2015-10-08
lastmod: 2015-10-08
slug: netcat
image: "/covers/linux.png"
tags:
  - netcat
  - network
  - nc
categories:
  - Linux
---


## To make a chat between computers on a local network

###### Server

`nc -l -p 6698`


###### Client

`nc ip-server 6698`


> Important: the conversation is sent as unencrypted tcp packets, so with a sniffer (wireshark) on the local network the packets can be read
