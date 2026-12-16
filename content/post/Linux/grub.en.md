---
title: Customising and recovering GRUB
description: Change the GRUB background image and recover the boot loader from a live USB when another system has overwritten it.
date: 2015-11-13
lastmod: 2026-12-17
slug: grub
image: "/covers/linux.png"
tags:
  - grub
categories:
  - Linux
---

> This article is from 2015 (Ubuntu 9.10 and GRUB in the MBR) and I updated it in 2026. The commands are for Debian/Ubuntu; on Fedora the equivalent of `update-grub` is `sudo grub2-mkconfig -o /boot/grub2/grub.cfg`.


## Changing the background image

GRUB's configuration is edited in `/etc/default/grub`, not in `/boot/grub/grub.cfg`, which is regenerated. To set a background image:

```bash
GRUB_BACKGROUND="/usr/share/images/grub/background.png"
```

The image should have the same resolution as the GRUB screen (`GRUB_GFXMODE`, for example `1024x768`).

Then regenerate the configuration:

```bash
sudo update-grub
```

`update-grub` is a shortcut for `sudo grub-mkconfig -o /boot/grub/grub.cfg`.


## Recovering the GRUB boot loader

The typical case: you install Windows or another system after Linux and the GRUB menu is gone. You fix it from a live distribution (an Ubuntu USB, for example) by reinstalling GRUB on the installed system.

Boot the live USB and open a terminal. List the disk partitions:

```bash
lsblk -f
```

Find your Linux root partition (here `/dev/sda2`) and mount it on `/mnt`:

```bash
sudo mount /dev/sda2 /mnt
```

If the machine boots in **UEFI** mode, also mount the EFI partition (a small FAT32 partition, usually the first one; here `/dev/sda1`):

```bash
sudo mount /dev/sda1 /mnt/boot/efi
```

Mount the file systems GRUB needs and chroot into your system:

```bash
for d in dev proc sys run; do sudo mount --rbind /$d /mnt/$d; done
sudo chroot /mnt
```

Reinstall GRUB. With **UEFI**:

```bash
grub-install --target=x86_64-efi --efi-directory=/boot/efi
```

With **BIOS** (MBR), giving the disk, not the partition (`/dev/sda`, not `/dev/sda1`):

```bash
grub-install --recheck /dev/sda
```

And regenerate the menu, which also detects the other installed systems:

```bash
update-grub
```

> If it does not detect Windows, since GRUB 2.06 you have to enable `os-prober` by adding `GRUB_DISABLE_OS_PROBER=false` to `/etc/default/grub` and running `update-grub` again.

Leave the chroot (`exit`) and reboot.
