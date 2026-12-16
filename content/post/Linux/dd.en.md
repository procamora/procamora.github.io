---
title: Using dd
description: Copy disks and partitions byte by byte with dd, and create images for backups.
date: 2015-11-08
lastmod: 2026-12-17
slug: dd
image: "/covers/linux.png"
tags:
  - dd
categories:
  - Linux
---


**dd** makes an exact byte-by-byte copy.

> **Careful:** dd overwrites the destination without asking. Check which disk is which with `lsblk` before running it: mixing up `if` (input) and `of` (output) wipes the wrong disk. The destination must not be mounted.

Examples (as root):

Clone a hard disk:

```bash
dd if=/dev/sda of=/dev/sdb bs=4M status=progress conv=fsync
```

Clone a partition:

```bash
dd if=/dev/sdc2 of=/dev/sda1 bs=4M status=progress conv=fsync
```

Create an image of a partition or disk (a good option for backups):

```bash
dd if=/dev/sda1 of=/home/user/backup.img bs=4M status=progress
```

And restore it:

```bash
dd if=/home/user/backup.img of=/dev/sda1 bs=4M status=progress conv=fsync
```

- `bs=4M` copies in 4 MiB blocks; the default (512 bytes) is much slower.
- `status=progress` shows progress (it used to be done by piping through `pv`: `dd if=/dev/sda | pv | dd of=/dev/sdb`).
- `conv=fsync` flushes everything to disk before finishing, so the copy is not reported as done with data still in cache.

> The image is a raw copy, not an ISO, even if it sometimes gets that extension. It is as big as the whole partition, even if it is nearly empty; if space matters, compress it on the fly: `dd if=/dev/sda1 bs=4M status=progress | gzip > backup.img.gz`.
