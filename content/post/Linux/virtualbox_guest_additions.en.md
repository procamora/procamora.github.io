---
title: VirtualBox Guest Additions
description: "To install the Guest Additions in VirtualBox from the ISO it provides, they need to be compiled, and so you need to have the required build libraries. These libraries are:"
date: 2020-04-07
lastmod: 2020-04-07
slug: virtualbox_guest_additions
image: "/covers/linux.png"
tags:
  - virtualbox
  - ubuntu
  - fedora
  - opensuse
  - debian
  - guest additions
  - linux mint
categories:
  - Linux
---


To install the Guest Additions in VirtualBox from the ISO it provides, they need to be compiled, and so you need to have the required build libraries. These libraries are:



##  Debian / Ubuntu / Linux Mint


On Debian-based systems you would have to install the following build tools, then reboot, then mount the ISO and run the script.


```bash
sudo apt install gcc make perl dkms linux-headers-$(uname -r) build-essential
reboot
# Mount the ISO and run the script
```


As an exception, on Ubuntu we can install the Guest Additions directly from the repositories with:

```bash
sudo apt install virtualbox-guest-x11 virtualbox-guest-utils virtualbox-guest-dkms
```




## Fedora

On Fedora the Guest Additions come installed by default, so nothing should need to be done, but in case you want to install them from the ISO, you would have to install:

```bash
sudo dnf update kernel*
sudo dnf install gcc automake make kernel-headers kernel-devel perl dkms elfutils-libelf-devel
# Mount the ISO and run the script
```









## openSUSE

On openSUSE you would have to install the following build tools, then mount the ISO and run the script.



```bash
sudo zypper install gcc make dkms kernel-devel kernel-default-devel
# Mount the ISO and run the script
```









https://www.linuxuprising.com/2019/01/manual-virtualbox-guest-additions.html
