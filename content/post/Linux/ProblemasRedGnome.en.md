---
title: Fixing a network problem in gnome
description: 
date: 2015-10-05
lastmod: 2015-10-05
slug: ProblemasRedGnome
image: "/covers/linux.png"
tags:
  - network
categories:
  - Linux
---


It sometimes happens that, when you have to install or set up a new computer, you simply expect everything to work as it should after installing all those megabytes. But that is not always the case, and since one's memory is not what it used to be, the search for a solution turns into a maze that is not easy to get out of.

This time (there will be others, no doubt), the culprit was Caja, when trying to access my raspberry via SAMBA to catch up on the latest episode of a show. With all the nerve in the world, it showed me the message:


> Could not display "network:///"
>
> Caja cannot handle "network" locations.
>

NOTE: I have confirmed the error shows up both in nautilus and in caja.

It only took a quick look to find out it was related to GVFS, since everything network-related in GNOME and its surroundings has to do with that package, but I had to spend a good fifteen minutes searching, sifting through the web in two different languages to find the solution. It is two measly packages:

`sudo apt-get install gvfs-backends libsmbclient`

And that's it, caja (or nautilus) will work as usual again, accessing the rest of the network via samba and ssh.

Source: [0][0]


[0]: https://debianhackers.net/cajanautilus-no-puede-con-las-direcciones-network/
