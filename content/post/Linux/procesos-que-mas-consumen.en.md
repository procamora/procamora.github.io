---
title: Processes using the most memory and CPU
description: Commands to see from the terminal which processes, programs or services use the most memory and CPU on Linux, and how to read the numbers
date: 2015-12-15
lastmod: 2026-12-17
slug: procesos-que-mas-consumen
image: "/covers/linux.png"
tags:
  - ps
  - top
  - console
categories:
  - Linux
---

In this post we will see several commands to find out which processes use the most memory and
CPU from the terminal, which is very useful on servers with no graphical environment or when a
machine is so slow it only responds over SSH.

## With ps

The 10 processes using the most memory:

```bash
ps -eo pid,user,%cpu,%mem,rss,comm --sort=-rss | head -n 11
```

- **rss**: the physical memory the process uses, in KiB.
- **--sort=-rss**: sorts from highest to lowest; with `--sort=-%cpu` it sorts by CPU.

`ps`'s `%CPU` is the average since the process started, not its current usage, so a process that
has been running for days and has just spiked barely stands out. For the current usage `top` is
better.

## With top

```bash
top -o %MEM
```

Inside `top`, `M` sorts by memory, `P` by CPU and `c` shows the full command. If we want the
result in a script or saved to a file, batch mode takes a single snapshot:

```bash
top -b -n 1 -o %CPU | head -n 17
```

[htop][htop] and [btop][btop] show the same thing in a more visual way, and let you kill
processes or filter by user from the interface itself.

## By program

Programs such as Chrome or Firefox spawn dozens of processes, so none of them stands out on its
own even though together they can take up several GB. Adding up the memory by command name shows
each program's total:

```bash
ps -eo rss=,comm= | awk '{m[$2]+=$1} END {for (c in m) printf "%8.1f MiB  %s\n", m[c]/1024, c}' | sort -rn | head
```

Summing RSS counts memory shared between processes (libraries, the browser's shared memory)
several times over, so the total comes out higher than the real one. [smem][smem] computes the
**PSS**, which splits shared memory between the processes that use it:

```bash
sudo smem -t -k -s pss -r | head
```

## By service

On a server it is usually more useful to know which service is using resources than which
process. `systemd-cgtop` shows the CPU, memory and I/O of each systemd service, adding up all its
processes:

```bash
systemd-cgtop -m
```

For a specific service, `systemctl status SERVICE` shows the total memory in the `Memory:` line.

[htop]: https://htop.dev/
[btop]: https://github.com/aristocratos/btop
[smem]: https://www.selenic.com/smem/
