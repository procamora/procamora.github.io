---
title: Download a youtube video with python
description: When we want to download a youtube video we have multiple options, both apps and online ones. The app that has given me the best results is youtube-dl.
date: 2016-01-25
lastmod: 2016-01-25
slug: descargar-video-youtube-con-python
image: "/covers/software.png"
tags:
  - python
  - youtube
  - pip
  - python
categories:
  - Software
---


# Introduction

When we want to download a youtube video we have multiple options, both apps and online ones. The app that has given me the best results is youtube-dl.



## youtube-dl

It lets us download both videos and playlists.

`sudo pip install youtube-dl`


`$ youtube-dl -f "(bestvideo+bestaudio/best)" "https://www.youtube.com/watch?v=tbVmV4XJNlo"`

[Documentation][doc]

[doc]: https://github.com/rg3/youtube-dl/blob/master/README.md#readme

## pytube

`sudo pip install pytube`

`pytube -e mp4 -r 720p "https://www.youtube.com/watch?v=tbVmV4XJNlo"`

[pytube]: https://github.com/nficano/pytube

Note: it does not allow downloading videos at 1080p as of today, 22/01/2016



## pafy

To install pafy

`sudo pip install pafy`

Download best available resolution (-b):

`$ ytdl -b "http://www.youtube.com/watch?v=cyMHZVT91Dw"`

to see the available qualities we run
ytdl tbVmV4XJNlo

and to choose which quality we want to download it in:
ytdl -n2 cyMHZVT91Dw

Source: [pafy][pafy]

[pafy]: https://web.archive.org/web/20180531030700/http://np1.github.io:80/pafy/

Note: it does not allow downloading videos at 1080p as of today, 22/01/2016

