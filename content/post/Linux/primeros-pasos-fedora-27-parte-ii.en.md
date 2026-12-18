---
title: First steps with Fedora 27 KDE Part II
description: "In this second part, I will configure the work environment (fstab, crontab, .ssh, etc) and the graphical environment"
date: 2017-03-30
lastmod: 2017-03-30
slug: primeros-pasos-fedora-27-parte-ii
image: "/covers/linux.png"
tags:
  - fedora
  - console
  - fedora27
categories:
  - Linux
---


# Introduction

In this second part, I will configure the work environment (fstab, crontab, .ssh, etc) and the graphical environment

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
*/7 *	*  *  *	procamora	cd /home/procamora/Documentos/Wiki-Personal/ && bash pushgit.sh >> /tmp/wiki.log 2>&1
```


## fstab file {#mark1}

`vim /etc/fstab`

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
//192.168.1.71/DiscoUSB   /mnt/DescargasPi    cifs      credentials=/home/procamora/.smbcredentials,iocharset=utf8,sec=ntlm  0  0
```


`vim /home/procamora/.smbcredentials`

```bash
#username=xxxxx
#password=xxxxx
```


## Private key {#mark2}

We will set up both the private key to connect to other machines without a password, and the public key so our other machines can connect to us with our private key

```bash
mkdir -p ~/.ssh
touch ~/.ssh/OpenSSH
vim ~/.ssh/OpenSSH        # we save the private key content
chmod 600 ~/.ssh/OpenSSH  # we remove the unneeded permissions
ssh-add ~/.ssh/OpenSSH    # we enter the passphrase and the key is now loaded
vim ~/.ssh/authorized_keys # we save the public key content
chmod 600 ~/.ssh/authorized_keys  # we remove the unneeded permissions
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
192.168.1.71    pi
```


## Configuring applications to autostart

```bash
systemctl enable sshd
systemctl enable smb
systemctl enable nmb
systemctl disable firewalld.service # only on the home PC
```


## bashrc file

Set this for the users: procamora, root

`vim .bashrc`

```bash
echo '
# User specific aliases and functions
alias ls="ls -lhGQ --color=auto"
alias rm="echo Use trash, or the full path i.e. /bin/rm"
alias which="alias | /usr/bin/which --tty-only --read-alias --show-dot --show-tilde"

export VISUAL=/usr/bin/vim
export EDITOR="$VISUAL"

' >> ~/.bashrc
```



## vim configuration


```bash
USERS="root procamora"

# We clone the repository
su -c "git clone --depth=1 https://github.com/amix/vimrc.git /opt/vim_runtime"

# We install it for the chosen users
su -c "sh /opt/vim_runtime/install_awesome_parameterized.sh /opt/vim_runtime $USERS"

# Give permissions on the files to the non-root users
su -c "chmod 755 /opt/vim_runtime/ -R"
su -c "chown procamora:procamora /home/procamora/.vimrc -R"

# to install for all users with home directories
#sh /opt/vim_runtime/install_awesome_parameterized.sh /opt/vim_runtime --all
```





# Graphical environment configuration {#header1}


## dolphin configuration

### View configuration

1. Go to `Control/Configure Toolbars`
    - Open terminal
    - Hidden files

2. Go to `Control/Adjust View Properties`
    - Sort by date Descending
    - Show hidden files
    - Apply to all folders
    - Use these view properties as default

### Shortcut configuration

![Dolphin shortcuts](/images/2017/2017-03-31-acceos_directos_dolphin.png)


```bash
dir="/home/procamora/"
ln -s /mnt/WD_BLACK/pablojoserocamora@gmail.com $dir # google drive directory
ln -s /home/procamora/pablojoserocamora@gmail.com/scripts/ $dir # scripts directory
ln -s /home/procamora/pablojoserocamora@gmail.com/Musica/* /home/procamora/Música/ # Link every album
```



## Power configuration

![power management configuration](/images/2017/2017-03-31-gestion_energia.png)



## Configuring applications to autostart


Go to `System Preferences/Startup and Shutdown/Autostart`

![power management configuration](/images/2017/2017-03-31-autoarranque.png)
