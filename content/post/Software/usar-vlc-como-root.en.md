---
title: Use vlc as root
description: When you run linux as root you get the following result
date: 2016-01-29
lastmod: 2016-01-29
slug: 2016_01_09_usar-vlc-como-root
image: "/covers/software.png"
tags:
  - vlc
  - linux
  - kali
categories:
  - Software
---


When you run linux as root you get the following result:

```
VLC is not supposed to be run as root. Sorry.
If you need to use real-time priorities and/or privileged TCP ports
you can use ./vlc2-wrapper (make sure it is Set-UID root and
cannot be run by non-trusted users first).
```

To run it successfully it is as simple as opening the vlc binary with a hex editor and replacing geteuid with getppid

`ghex /usr/bin/vlc`

search for: geteuid

replace with: getppid

<br />

With python:
```python
#!/usr/bin/env python
# -*- coding= utf-8 -*- #

nombre_fichero = 'vlc'


with open(nombre_fichero, 'rb') as f:
	s=f.read()

s=s.replace(b'geteuid', b'getppid')

with open(nombre_fichero, 'wb') as f:
	f.write(s)
```
<br />
With bash:
```bash
sed -i 's/geteuid/getppid/' /usr/bin/vlc
```

<br />

If vlc was installed from the tarball, it would be as simple as recompiling it passing ***--enable-run-as-root*** to ***./configure***.

Sources: [taringa][0]


[0]: http://www.taringa.net/posts/linux/18950109/Usar-vlc-en-Kali-Linux-como-root.html
