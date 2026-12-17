---
title: Install popcorn-time
description: 
date: 2015-08-02
lastmod: 2015-08-02
slug: popcorn_time
image: "/covers/software.png"
tags:
  - popcorn
  - linunx
categories:
  - Software
---

## popcorn time is a program for streaming movies and series

##### First we add the repositories to our system
`sudo echo "deb http://ppa.launchpad.net/webupd8team/popcorntime/ubuntu trusty main" | tee /etc/apt/sources.list.d/webupd8team-popcorntime.list`

`sudo echo "deb-src http://ppa.launchpad.net/webupd8team/popcorntime/ubuntu trusty main" | tee -a /etc/apt/sources.list.d/webupd8team-popcorntime.list`


##### We add the public key to certify it is a valid package
`sudo apt-key adv --keyserver keyserver.ubuntu.com --recv-keys EEA14886`


##### We update our repositories
`sudo apt-get update`


##### Install popcorn time
`sudo apt-get install popcorn-time`


##### Now we can run it; it will show up in the *internet* list in gnome
`popcorn-time`
