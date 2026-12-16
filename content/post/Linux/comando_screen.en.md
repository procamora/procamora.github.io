---
title: Using screen
description: Basic use of screen on Linux
date: 2015-12-06
lastmod: 2026-12-17
slug: screen-usage
image: "/covers/linux.png"
tags:
  - screen
  - console
categories:
  - Linux
---

GNU Screen is a terminal tool to create and manage several sessions and programs at once from a single terminal.

It also lets you close the terminal and reattach later to the screen session, which keeps the "virtual terminals" you had open.


Install: `sudo apt install screen` (Debian/Ubuntu) or `sudo dnf install screen` (Fedora)


### Basic options
```
-S sockname  Names the session [pid].sockname.
-ls          Lists the open screen sessions.
-r           Reattaches to a session. You can give its name, e.g. screen -r sockname
-t title     Sets a window title.
```
Example: `screen -S SessionName -t WindowName`


### Managing windows

```bash
[Ctrl]+[A],[C]         Opens another virtual terminal
[Ctrl]+[A],[N]         Switches to the next terminal
[Ctrl]+[A],[Shift]+[A] Renames the terminal; by default they are all called bash

[Ctrl]+[A],[D]         Detaches without stopping the running processes
[Ctrl]+[D]             Closes the terminal; if it is the only one, exits screen

[Ctrl]+[A],[x]         Locks the session until you enter the user's password

[Ctrl]+[A],[?]         Shows the key bindings
```

### Example

The typical case: start a long-running process on a server and be able to close the SSH connection without stopping it.

```bash
screen -S copy             # create a session called copy
rsync -av /data/ /backup/  # start the process
# [Ctrl]+[A],[D] to detach without stopping it

screen -ls                 # later, list the sessions
screen -r copy             # and reattach
```


Sources (Spanish): [0][0] [1][1]

[0]: http://www.muylinux.com/2009/01/05/gestion-remota-desconectando
[1]: https://dreyacosta.com/jugando-con-screen-un-manejador-de-sesiones-linux/
