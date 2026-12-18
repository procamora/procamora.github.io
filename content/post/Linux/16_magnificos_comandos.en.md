---
title: 16 useful commands
description: 
date: 2015-11-16
lastmod: 2015-11-16
slug: 16_magnificos_comandos
image: "/covers/linux.png"
tags:
  - linux
categories:
  - Linux
---



######1. Check how much free RAM you have:
`free`


######2. Where the application you just installed is (every directory)
`whereis [app]`


######3. Disk space usage
`df -h`


######4. Create a playlist of the audio files in a folder.
`ls -R > playlist.m3u`


######5. Kill a process by its name
`sudo killall` for example: `sudo killall firefox`. Or via pid (program id): `sudo kill`

to see the pid: `pidof` for example: `pidof firefox`

or you can try viewing the list of processes currently running with:
`ps -e`


######6. Find the version of installed software:
`sudo apt-cache policy`


######7. Find the UUID of your partitions:
`ls /dev/disk/by-uuid/ -alh`


######8. Show the top ten processes currently running – sorted by memory usage:
`ps aux | sort -nrk 4 | head`


######9. Set a sound alarm for when an IP address comes online
`ping -i 60 -a IP_address`


######10. Mount an .iso file on UNIX/Linux:
`mount /path/to/file.iso /mnt/cdrom -oloop`


######11. Share a file over http port 80:
`nc -w 5 -v -l -p 8081 < file.ext`

From the other machine, open a web browser and go to the ip of the machine you want to run netcat from, **http://ip-address:8081**
If you have any web server listening on port 80, you would need to stop it or choose another port before launching: net cat ;-)

>Note: you need to install the netcat tool


######12. Extract an audio stream from an AVI file using mencoder:
`mencoder "${file}" -of rawaudio -oac mp3lame -ovc copy -o
audio/"${file/%avi/mp3}`


######13. Capture video from the linux desktop:
`ffmpeg -f x11grab -s wxga -r 25 -i :0.0 -sameq /tmp/out.mpg`


######14. Download a complete website:
`wget --random-wait -r -p -e robots=off -U mozilla http://www.example.com`


######15. Kill: a process that is locking a file:
`fuser -k filename`


######16. Port scanning using telnet:
`HOST=127.0.0.1;for((port=1;port/dev/null | grep 'Connected to' >
/dev/null; then echo -en "nnport $port/tcp is opennn";fi;done | grep open`
