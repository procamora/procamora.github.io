---
title: First steps with Fedora 32 KDE Part II
description: In this second part, I will configure the work environment (fstab, crontab, .ssh, etc) and the graphical environment.
date: 2020-06-21T01:07:00
lastmod: 2020-06-21T01:07:00
slug: primeros-pasos-fedora-32-parte-ii
image: "/covers/linux.png"
tags:
  - fedora
  - consola
  - fedora32
  - rpmfusion
  - dnf
categories:
  - Linux
---


# Introduction

In this second part, I will configure the work environment (fstab, crontab, .ssh, etc) and the graphical environment.

- [Files](#header0)
    - [crontab file](#mark0)
    - [fstab file](#mark1)
    - [Private key](#mark2)
- [Graphical environment](#header1)


# File configuration {#header0}

## crontab file {#mark0}

`vim /etc/crontab`

```bash
SHELL=/bin/bash
PATH=/sbin:/bin:/usr/sbin:/usr/bin
MAILTO=root

# For details see man 4 crontabs

# Example of job definition:
# .---------------- minute (0 - 59)
# |  .------------- hour (0 - 23)
# |  |  .---------- day of month (1 - 31)
# |  |  |  .------- month (1 - 12) OR jan,feb,mar,apr ...
# |  |  |  |  .---- day of week (0 - 6) (Sunday=0 or 7) OR sun,mon,tue,wed,thu,fri,sat
# |  |  |  |  |
# *  *  *  *  * user-name  command to be executed
# 0 *	*  *  *	procamora	cd /home/procamora/ && ./rsync_samba.sh >/tmp/rsync.log 2>&1 
# 0 */2	*  *  *	procamora	cd /home/procamora/BoxCryptor/ && ./rsync_i7.sh >/tmp/rsync_gdrive.log 2>&1
0 22	*  *  *	procamora	python3 /home/procamora/scripts/backup.py i7_rsync.sh >> /tmp/rsync_gdrive.log 2>&1
*/7 *	*  *  *	procamora	cd /home/procamora/Documents/Wiki-Personal/ && bash pushgit.sh >> /tmp/wiki.log 2>&1
```



## fstab file {#mark1}

```bash
sudo mkdir -p /mnt/{WD_BLACK,640Gb,pi,zero}
sudo chown $USER:$USER /mnt/{WD_BLACK,640Gb,pi,zero}
vim /etc/fstab
```


```bash
#
# /etc/fstab
# Created by anaconda on Wed Mar 29 21:50:12 2017
#
# Accessible filesystems, by reference, are maintained under '/dev/disk'
# See man pages fstab(5), findfs(8), mount(8) and/or blkid(8) for more info
# Default partitions
UUID=9c64fe32-84c5-4954   /                   ext4      defaults,relatime               1 1
UUID=659ee856-118a-433b   /boot               ext4      defaults,relatime               1 2
UUID=F6DB-090A            /boot/efi           vfat      umask=0077,shortname=winnt      0 2
UUID=7f4fc31b-e92d-4d31   /home               ext4      defaults,relatime               1 2
/dev/mapper/fedora-swap   swap                swap      defaults                        0 0
# NTFS disk with full permissions + the ability to use chmod
UUID=EE3A29F53A29BC09     /mnt/WD_BLACK       ntfs-3g   permissions,locale=es_ES.utf8   0 2
# Network drive mounted via samba
#//192.168.1.71/DiscoUSB   /mnt/DescargasPi    cifs      credentials=/home/procamora/.smbcredentials,iocharset=utf8,sec=ntlm  0  0
```




## Private key {#mark2}

We will set up both the private key to connect to other machines without needing a password, and the public key so that other machines of ours can connect to us using our private key

```bash
mkdir -p ~/.ssh
touch ~/.ssh/OpenSSH
vim ~/.ssh/OpenSSH        # paste the private key contents
chmod 600 ~/.ssh/OpenSSH  # remove the unneeded permissions
ssh-add ~/.ssh/OpenSSH    # enter the password and the key is now loaded
vim ~/.ssh/authorized_keys # paste the public key contents
chmod 600 ~/.ssh/authorized_keys  # remove the unneeded permissions
chmod 700 ~/.ssh
```


## hosts file {#mark3}

`vim /etc/hosts`

```bash
127.0.0.1       localhost 4770K localhost4
::1             localhost 4770K localhost6
192.168.1.1     router
192.168.1.59    4770K
192.168.1.55    xiaomi
192.168.1.71    rp3
192.168.1.72    zero
```


## Configuring auto-start applications

```bash
systemctl enable sshd
#systemctl enable smb
#systemctl enable nmb
systemctl disable firewalld.service # only on the home PC
```




# Graphical environment configuration {#header1}


```bash
DIRS=( Documents Downloads Public Pictures Videos Templates Music Desktop )
for dirs in "${DIRS[@]}"; do
    test $(ls $HOME/$dirs/ | wc -l) = 0 && rm -rf $HOME/$dirs && ln -s /media/data/$dirs $HOME/$dirs
done
test -d $HOME/Programs || ln -s /media/data/Programs $HOME/Programs

kwriteconfig5 --file "$HOME/Documents/.directory" --group "Desktop Entry" --key "Icon" "folder-documents"
kwriteconfig5 --file "$HOME/Downloads/.directory" --group "Desktop Entry" --key "Icon" "folder-downloads"
kwriteconfig5 --file "$HOME/Public/.directory" --group "Desktop Entry" --key "Icon" "folder-public"
kwriteconfig5 --file "$HOME/Pictures/.directory" --group "Desktop Entry" --key "Icon" "folder-pictures"
kwriteconfig5 --file "$HOME/Videos/.directory" --group "Desktop Entry" --key "Icon" "folder-videos"
kwriteconfig5 --file "$HOME/Templates/.directory" --group "Desktop Entry" --key "Icon" "folder-templates"
kwriteconfig5 --file "$HOME/Music/.directory" --group "Desktop Entry" --key "Icon" "folder-music"
kwriteconfig5 --file "$HOME/Desktop/.directory" --group "Desktop Entry" --key "Icon" "desktop"
kwriteconfig5 --file "$HOME/scripts/.directory" --group "Desktop Entry" --key "Icon" "folder-script"
```

## Dolphin configuration

### View configuration

1. Go to `Control/Configure Toolbars`
    - Open Terminal
    - Hidden Files

2. Go to `Control/Adjust View Properties`
    - Sort by Date Descending
    - Show hidden files
    - Apply to all folders
    - Use these view properties as default

### Shortcut configuration

![Dolphin shortcuts](/images/2017/2017-03-31-acceos_directos_dolphin.png)


```bash
ln -rs /mnt/WD_BLACK/Insync/pablojoserocamora@gmail.com/GoogleDrive ~/pablojoserocamora@gmail.com
ln -s ~/pablojoserocamora@gmail.com/scripts/ ~ # scripts directory
ln -s ~/pablojoserocamora@gmail.com/Musica/* ~/Music/ # Link all the albums
```



## Installing bspwm

```bash
git clone git@github.com:procamora/custom_workspace.git ~/Documents/custom_workspace
cd ~/Documents/custom_workspace
chmod u+x custom_workspace.sh
./custom_workspace.sh all
```
