---
title: Install spotify on kali
description: Download the spotify package from its official repository, or from the downloads directory
date: 2016-01-31
lastmod: 2016-01-31
slug: instalar-spotify-kali
image: "/covers/software.png"
tags:
  - spotify
  - kali
  - linux
categories:
  - Software
---



Download the spotify package from its [official repository][0], or from the [downloads][1] directory

Once downloaded, install it with dpkg

`dpkg -i Descargas/spotify-client-0.9.17_0.9.17.8.gd06432d.31-1_amd64.deb`


<br />
***Caution***

Do not do it from the graphical interface, as it hangs halfway through the installation; install it with dpkg


On kali I get this error

`spotify: error while loading shared libraries: libgcrypt.so.11: 
cannot open shared object file: No such file or directory `

It is fixed by installing the libgcrypt11 library; you can download it from its [official][2] repository or from the [downloads][3] directory

Once downloaded, run:

`dpkg -i libgcrypt11_1.5.0-5+deb7u1_amd64.deb`

[0]: http://repository.spotify.com/pool/non-free/s/spotify/ "spotify repository"
[1]: /../descargas/spotify-client-0.9.17_0.9.17.8.gd06432d.31-1_amd64.deb
[repositorio]: http://repository.spotify.com/pool/non-free/s/spotify/
[2]: https://packages.debian.org/wheezy/libgcrypt11
[3]: /../descargas/libgcrypt11_1.5.0-5+deb7u3_amd64.deb
