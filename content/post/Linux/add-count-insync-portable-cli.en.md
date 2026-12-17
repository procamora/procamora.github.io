---
title: Add count insync portable cli
description: 
date: 2016-06-21
lastmod: 2016-06-21
slug: add-count-insync-portable-cli
image: "/covers/linux.png"
tags:
  - insync
  - raspberrypi
  - arm
categories:
  - Linux
---






To use Insync from the console on a Raspberry there are 2 builds available:

- [armhf][armhf]
- [armel][armel]


The first thing is to find out which of the 2 versions is needed; for that we have two options, both of which involve reading


```bash
readelf -A /proc/self/exe | grep Tag_ABI_VFP_args

readelf -A /lib/arm-linux-gnueabihf/libc.so.6 | grep Tag_ABI_VFP_args
```


If we get the line _Tag_ABI_VFP_args: VFP registers_ then it is armhf; if the line is not there it is armel.



[armhf]: /downloads/insync/insync-armhf_1.3.17.36167_i386.tar.bz2
[armel]: /downloads/insync/insync-armel_1.3.17.36167_i386.tar.bz2


Once we have downloaded the build we need, in my case armhf



```bash
wget https://d2t3ff60b2tol4.cloudfront.net/test_builds/armhf/insync-armhf_1.3.17.36167_i386.tar.bz2
# or
wget procamora.github.io/downloads/insync/insync-armhf_1.3.17.36167_i386.tar.bz2
```


We decompress the downloaded file:


```bash
tar -xjf insync-armhf_1.3.17.36167_i386.tar.bz2
```


We go into the directory that was created and start the process:


```bash
./insync-portable start 
```


It will ask us to add a new account; for that we need an access token for our google account, which is done at the following url: [https://insynchq.com/auth][insynchq].

[insynchq]: https://insynchq.com/auth



```bash
./insync-portable add_account --auth-code 34/P23489sd4sHp08785548ssssswf8s7df7sdflk_KLl33235s7d8a456
```



We can also manage the account to only download the folders we want with:


```bash
./insync-portable manage_selective_sync mail@gmail.com
```






Sources: [0][help], [1][forums], [2][sneakykoder]


[help]: https://web.archive.org/web/20260616161617/https://help.insynchq.com/en/articles/112904-linux-insync-on-raspberry-pi
[forums]: https://forums.insynchq.com/t/how-to-test-insync-on-raspberry-pi/36
[sneakykoder]: https://web.archive.org/web/20141013043416/http://sneakykoder.wordpress.com:80/2013/09/24/insync-google-drive-in-linux/
