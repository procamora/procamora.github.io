---
title: First steps with Fedora 27 KDE Part I
description: In this first part I will list all the libraries and programs I usually install on Fedora 25 with KDE; in the second part I will configure the work environment (fstab, crontab, .ssh, etc)
date: 2017-03-30
lastmod: 2017-03-30
slug: primeros-pasos-fedora-27-parte-i
image: "/covers/linux.png"
tags:
  - fedora
  - console
  - fedora27
  - rpmfusion
  - dnf
categories:
  - Linux
---


# Introduction

In this first part I will list all the libraries and programs I usually install on Fedora 25; in the second part I will configure the work environment (fstab, crontab, .ssh, etc)


- [RPMFusion](#mark0)
- [Basic libraries](#mark1)
- [Compilation](#mark2)
- [Compression](#mark3)
- [Codecs](#mark4)
- [DVDs](#mark5)
- [Basic programs](#mark6)
- [HP](#mark7)
- [Insync](#mark8)
- [Pandoc](#mark9)
- [Spotify](#mark10)
- [Atom](#mark11)
- [Visual Studio Code](#mark12)
- [Skype](#mark13)
- [Teamviewer](#mark14)
- [Dropbox](#mark15)
- [Gitkraken](#mark16)
- [Pycharm](#mark17)
- [Telegram](#mark18)
- [Eclipse](#mark19)
- [Google Chrome](#mark21)
- [Google Music](#mark22)
- [system-config-samba](#mark23)
- [nvidia drivers](#mark24)
- [Peek](#mark25)



## Initial update

The first thing to do is update the system and reboot it; there will likely be a large number of packages to update, along with the kernel update, so afterwards it is good to reboot the system.

```bash
sudo dnf update
reboot
```

## Removing unneeded programs

```bash
sudo dnf remove dragon calligra-core
```



## Adding the RPMFusion repository {#mark0}

This repository is needed for several packages we will install afterwards (it has important programs and nonfree packages).

```bash
sudo dnf install https://download1.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm
```


## Packages and libraries I use most {#mark1}

A set of basic libraries and utilities, Spanish translations of programs, a spell checker, etc.

```bash
sudo dnf install kde-i18n-Spanish mythes-es hyphen-es autocorr-es hunspell-es langpacks-es \
aspell-es man-pages-es-extra kde-l10n-es android-tools expect flac-libs \
fluid-soundfont-common  encfs samba wine curl system-config-users meld youtube-dl \
wget iftop 
```

## Java

```bash
sudo dnf install java-openjdk java-1.8.0-openjdk-javadoc java-1.8.0-openjdk-devel
```


## Basic build tools {#mark2}

A set of basic build libraries

```bash
sudo dnf install kernel-headers kernel-devel git make libxml2 libxml2-devel mercurial \
cmake python-devel python3-devel gcc-c++ dkms openssl-devel
```


# Compression and decompression {#mark3}

A set of basic compression and decompression libraries

```bash
sudo dnf install p7zip p7zip-plugins zip unzip unrar
```


## Codecs {#mark4}

A set of codecs needed to play back audio with proprietary code (mp3, etc)

```bash
sudo dnf install gstreamer gstreamer1-libav gstreamer1-plugins-bad-free-extras \
gstreamer1-plugins-bad-freeworld gstreamer1-plugins-good-extras pavucontrol \
gstreamer-ffmpeg gstreamer-plugins-bad gstreamer-plugins-bad-free-extras \
gstreamer-plugins-ugly ffmpeg ffmpeg-libs libmatroska xvidcore libva-vdpau-driver \
libvdpau libvdpau-devel gstreamer1-vaapi gstreamer1-plugins-base-tools mencoder \
alsa-firmware gstreamer1-plugins-ugly
```


## DVD support {#mark5}

A set of libraries needed to play DVDs

```bash
sudo dnf install lsdvd libdvbpsi libdvdread libdvdnav
```


## Basic programs {#mark6}

```bash
sudo dnf install VirtualBox vim yakuake libreoffice libreoffice-langpack-es \
gnome-disk-utility sqlitebrowser gimp vlc fritzing kdenlive frei0r-plugins \
calibre picard chromaprint-tools arduino vokoscreen filezilla
```


## HP devices (printer) {#mark7}

```bash
sudo dnf install hplip hplip-common libsane-hpaio hplip-gui
```


# Insync {#mark8}

```bash
sudo rpm --import https://d2t3ff60b2tol4.cloudfront.net/repomd.xml.key
sudo echo "[insync]
name=insync repo
baseurl=http://yum.insynchq.com/fedora/\$releasever/
gpgcheck=1
gpgkey=https://d2t3ff60b2tol4.cloudfront.net/repomd.xml.key
enabled=1
metadata_expire=120m" > /etc/yum.repos.d/insync.repo
sudo dnf install insync insync-dolphin
```


# Pandoc {#mark9}

```bash
sudo dnf install pandoc texlive texlive texlive-latex texlive-xetex texlive-xetex-def \
texlive-collection-latexrecommended texlive-collection-xetex texlive-collection-latex
```


## Spotify {#mark10}

```bash
sudo dnf config-manager --add-repo=http://negativo17.org/repos/fedora-spotify.repo
sudo dnf install spotify-client
```


## Atom {#mark11}

```bash
programa="atom.x86_64.rpm"
wget -O $programa https://atom.io/download/rpm
sudo dnf -y install $programa
rm $programa
```


## Visual Studio Code {#mark12}

```bash
sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc
sudo sh -c 'echo -e "[code]\nname=Visual Studio Code\nbaseurl=https://packages.microsoft.com/yumrepos/vscode\nenabled=1\ngpgcheck=1\ngpgkey=https://packages.microsoft.com/keys/microsoft.asc" > /etc/yum.repos.d/vscode.repo'
dnf check-update
sudo dnf install code
```


## Skype {#mark13}

```bash
sudo dnf install https://go.skype.com/skypeforlinux-64.rpm
```


## Teamviewer {#mark14}

```bash
sudo dnf install https://download.teamviewer.com/download/linux/teamviewer.x86_64.rpm
```


## Dropbox {#mark15}

```bash
sudo dnf install https://www.dropbox.com/download?dl=packages/fedora/nautilus-dropbox-2015.10.28-1.fedora.x86_64.rpm
```


## Gitkraken {#mark16}

```bash
programa="gitkraken-amd64.tar.gz"
wget -O $programa https://release.gitkraken.com/linux/gitkraken-amd64.tar.gz
mv $programa ~/Programas/ && cd ~/Programas/
tar -xvf $programa && rm $programa && cd -
```


## Pycharm Community {#mark17}

```bash
programa="pycharm-community-2017.1.tar.gz"
wget -O $programa https://download.jetbrains.com/python/pycharm-community-2017.1.tar.gz
mv $programa ~/Programas/ && cd ~/Programas/
tar -xvf $programa && rm $programa && cd -
```


## Telegram {#mark18}

```bash
programa="telegram.tar.xz"
wget -O $programa https://tdesktop.com/linux
mv $programa ~/Programas/ && cd ~/Programas/
tar -xvf $programa && rm $programa && cd -
```


## Eclipse {#mark19}

```bash
programa="eclipse-inst-linux64.tar.gz"
wget -O $programa http://mirror.ibcp.fr/pub/eclipse//oomph/epp/neon/R2a/eclipse-inst-linux64.tar.gz
mv $programa ~/Programas/ && cd ~/Programas/
tar -xvf $programa && rm $programa && cd -
```


## Google Chrome {#mark21}

Download the RPM from here: [url][gchrome]

[gchrome]: https://www.google.com/chrome/browser/desktop/index.html


## Google Music {#mark22}

Download the RPM from here: [url][gmusic]

[gmusic]: https://www.googleplaymusicdesktopplayer.com/#!


## system-config-samba {#mark23}

Download the RPM from here: [url][system-config-samba]

[system-config-samba]: https://rpmfind.net/linux/rpm2html/search.php?query=system-config-samba



## Install nvidia drivers {#mark24}

```bash
https://www.if-not-true-then-false.com/2015/fedora-nvidia-guide/
```



Source: [url][urlnvidia]

[urlnvidia]: http://unix.stackexchange.com/questions/251629/how-to-install-nvidia-proprietary-drivers-on-fedora-23



## Peek to record the screen and create a gif/mp4 {#mark25}

```bash
sudo dnf config-manager --add-repo http://download.opensuse.org/repositories/home:/Bajoja/Fedora_25/home:Bajoja.repo
sudo dnf install peek
```


## Sublime Text 3 {#mark26}

```bash
sudo rpm -v --import https://download.sublimetext.com/sublimehq-rpm-pub.gpg
sudo dnf config-manager --add-repo https://download.sublimetext.com/rpm/stable/x86_64/sublime-text.repo
sudo dnf install sublime-text
```





Url [gitgub][peek]

[peek]: https://github.com/phw/peek#fedora
