---
title: Diffing installed packages
description: 
date: 2015-12-06
lastmod: 2015-12-06
slug: verdiferentespaquetes
image: "/covers/linux.png"
tags:
  - fedora
  - dnf
  - apt
  - debian
categories:
  - Linux
---



## PC 1 (WORKING)

### Debian-based systems

```bash
#get all the installed packages that are not libraries or common
dpkg --get-selections | grep -v deinstall  | awk '{print $1}' | egrep -v '^lib.*|common' > i5.tmp
```

### Fedora-based systems
```bash
dnf list installed | awk '{print $1}' | egrep -v '^lib.*|common' > i5.tmp
```

## PC 2 (FRESHLY INSTALLED)

```bash
#!/bin/bash

#get all the installed packages that are not libraries or common
dpkg --get-selections | grep -v deinstall  | awk '{print $1}' | egrep -v '^lib.*|common' > i7.tmp

diff i5.tmp i7.tmp > test.tmp

#clean up the unnecessary lines created by diff
#egrep -v '[0-9]+[a-z]+[0-9]+' test.tmp > test2.tmp # another way to get the differences
sed -Ei '/[0-9]+[a-z]+[0-9]+|> |---/d' test.tmp # does not work with -e, look into it

# add the sudo
sed -i 's/< /sudo apt-get -y install /g' test.tmp

bash test.tmp
```


IN THE FUTURE MAKE A SCRIPT TAKING A PARAMETER TO USE IT


script.py -p origen
script.py -p destino
script.py -o instalar
