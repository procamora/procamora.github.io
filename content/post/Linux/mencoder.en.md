---
title: Change video format
description: 
date: 2015-10-22
lastmod: 2015-10-22
slug: mencoder
image: "/covers/linux.png"
tags:
  - mencoder
categories:
  - Linux
---


###### Change the video format
`mencoder -idx 'videooriginal.ogv' -ovc lavc -oac mp3lame -o 'videofinal.flv'`


###### Add subtitles to a video
`mencoder 'VideoOriginal.avi' -sub 'ArchivoDeSubtitulos.srt' -subcp utf-8 -oac copy -ovc xvid -xvidencopts pass=1 -o 'VideoDeSalida.avi'`


###### Join 2 videos
`mencoder -oac copy -ovc copy -o 'video_completo.avi' 'parte1.avi' 'parte2.avi'`
