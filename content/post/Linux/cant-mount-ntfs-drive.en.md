---
title: Can't mount an NTFS drive on Linux
description: What to do when Linux won't mount an NTFS drive because Windows left it hibernated or with a dirty filesystem, or because the drive has physical errors
date: 2016-02-11
lastmod: 2026-12-17
slug: cant-mount-ntfs-drive
image: "/covers/linux.png"
tags:
  - ntfs
  - linux
categories:
  - Linux
---

In this post we will see what to do when Linux refuses to mount an NTFS drive. There are two very
different causes, and it is worth telling which one it is before trying to fix it, since on a
failing drive any repair attempt can make the data loss worse.

## Identifying the error

The mount message and the last kernel lines usually show the cause:

```bash
sudo mount /dev/sdX1 /mnt
sudo dmesg | tail -n 20
```

- **Windows is hibernated, refused to mount** or **The disk contains an unclean file system**:
  Windows did not close the filesystem properly.
- **Input/output error**, such as `Failed to read NTFS $Bitmap`, and read errors for `sdX` in
  `dmesg`: the problem is the drive itself.

## Windows left the drive dirty

This is the most common case on internal dual-boot drives, or on external drives unplugged
without being ejected. Since Windows 8, **fast startup** makes shutting down actually a
hibernation, so the drive stays locked for other systems.

The correct fix is to boot Windows and shut it down fully, or disable hibernation from an
administrator console, and check the drive:

```
powercfg /h off
chkdsk /f X:
```

If we do not have Windows on hand, `ntfsfix` (the `ntfs-3g` package) fixes some basic errors and
flags the volume so Windows checks it on the next boot. It does not replace `chkdsk`:

```bash
sudo ntfsfix /dev/sdX1
```

If we only need to read the data, we can mount it read-only with the kernel's `ntfs3` driver
(since version 5.15), forcing the mount even though it is flagged as dirty:

```bash
sudo mount -t ntfs3 -o ro,force /dev/sdX1 /mnt
```

## The drive has physical errors

If there are input/output errors, the first thing is to check the drive's SMART status (the
`smartmontools` package):

```bash
sudo smartctl -a /dev/sdX
```

Non-zero values in `Reallocated_Sector_Ct`, `Current_Pending_Sector` or `Offline_Uncorrectable`
mean the drive is failing. In that case `chkdsk` and `ntfsfix` should not be run on it, since
every read can degrade it further and the repair can write off files that were still
recoverable.

The first thing is to take an image with [GNU ddrescue][ddrescue], which first copies the areas
that read fine and then retries the damaged ones, saving progress to a map file so it can resume
if interrupted:

```bash
sudo ddrescue -n /dev/sdX disco.img disco.map
sudo ddrescue -r3 /dev/sdX disco.img disco.map
```

Afterwards we always work on the image, for example mounting it read-only
(`sudo mount -o ro,loop,offset=...`) or opening it with `testdisk` or `photorec` to recover
files, and the original drive is set aside.

[ddrescue]: https://www.gnu.org/software/ddrescue/
