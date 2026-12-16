---
title: Encrypting a disk with LUKS
description: LUKS is the standard for disk encryption on Linux. It keeps its configuration in the partition header, so you can take the disk to another machine and open it there.
date: 2015-11-12
lastmod: 2026-12-17
slug: encryptluks
image: "/covers/linux.png"
tags:
  - linux
  - luks
  - cryptsetup
categories:
  - Linux
---


LUKS is the standard for disk encryption on Linux. Unlike other solutions, it keeps the configuration it needs in the partition header, so you can take the disk to another machine and open it there with nothing but the passphrase.

I will show how to set up an external disk encrypted with LUKS2, the default format of `cryptsetup` since version 2.1.

> This article is from 2015 and I rewrote it in 2026: the original used Debian 6 and LUKS1.

> **Careful:** `luksFormat` and `badblocks -w` erase everything on the partition. Double-check the disk name before running them.


## 1. Install cryptsetup

```bash
sudo dnf install cryptsetup   # Fedora
sudo apt install cryptsetup   # Debian/Ubuntu
```

Current distributions load the `dm_crypt` module when needed. To check:

```bash
lsmod | grep dm_crypt
```


## 2. Prepare the disk

Find the disk with `lsblk`. Here it is an external disk, `sdX`, with a single partition, `sdX1`:

```bash
lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS
```

If the disk is not new, check it for bad blocks first. `badblocks -w` writes over the whole disk (erasing its data) and takes several hours:

```bash
sudo badblocks -s -w -b 4096 /dev/sdX1
```

On an SSD it makes no sense: check its SMART status with `sudo smartctl -a /dev/sdX` instead.


## 3. Encrypt the partition

```bash
sudo cryptsetup luksFormat --type luks2 /dev/sdX1
```

It asks you to type `YES` in capitals and to choose a passphrase. With the defaults, data is encrypted with `aes-xts-plain64` and the key is derived from the passphrase with `argon2id`. You can see this in the header:

```bash
sudo cryptsetup luksDump /dev/sdX1
```


## 4. Open the partition and create the file system

An encrypted volume cannot be read directly: you open it, and `cryptsetup` exposes it as a device under `/dev/mapper/`. Here I call it `data`:

```bash
sudo cryptsetup open /dev/sdX1 data
sudo mkfs.ext4 /dev/mapper/data
```


## 5. Mount and unmount

```bash
sudo mkdir -p /mnt/data
sudo mount /dev/mapper/data /mnt/data
```

To unmount and close it:

```bash
sudo umount /mnt/data
sudo cryptsetup close data
```


## 6. Mount it at boot

To have the machine ask for the passphrase at boot and mount the disk, you need two files. First get the UUID of the encrypted partition (better than `/dev/sdX1`, which can change between boots):

```bash
sudo cryptsetup luksUUID /dev/sdX1
```

`/etc/crypttab` opens the volume:

```
data   UUID=<uuid>   none   luks,nofail
```

`/etc/fstab` mounts it:

```
/dev/mapper/data   /mnt/data   ext4   defaults,nofail   0   2
```

`nofail` keeps the boot from hanging if the external disk is not plugged in. For an internal disk you can drop it.


## 7. Back up the header

If the LUKS header gets damaged, the data is lost even if you know the passphrase. Keep a copy somewhere other than the disk:

```bash
sudo cryptsetup luksHeaderBackup /dev/sdX1 --header-backup-file luks-header-data.img
```

That copy opens the disk with the passphrase it had when you made it, so store it somewhere safe and make a new one if you change the passphrase.

You can also add a second, backup passphrase (LUKS2 supports up to 32):

```bash
sudo cryptsetup luksAddKey /dev/sdX1
```


## Older disks with LUKS1

A disk encrypted with LUKS1 can be converted to LUKS2 without losing data, with the volume closed and **after** backing up the header:

```bash
sudo cryptsetup convert --type luks2 /dev/sdX1
```
