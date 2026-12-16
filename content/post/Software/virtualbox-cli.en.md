---
title: VirtualBox CLI
description: Manage VirtualBox virtual machines from the terminal with VBoxManage.
date: 2019-10-17
lastmod: 2026-12-17
slug: virtualbox-cli
image: "/covers/software.png"
tags:
  - virtualbox
  - console
categories:
  - Software
---


# List virtual machines

```bash
VBoxManage list vms
```


```
"FedoraServer" {e5cfa75c-0145-4de8-94ca-fa3357563d6a}
"win7_drive_UNI" {be4acbeb-3920-4ada-9d39-00c27adc785c}
"Kali" {f355d814-0561-49ea-90a2-71d9124d2957}
```


# Start a machine

You can start a virtual machine by name or by ID. With `--type headless` it starts without a window, useful on a server.


```bash
VBoxManage startvm "Kali"
VBoxManage startvm f355d814-0561-49ea-90a2-71d9124d2957
VBoxManage startvm "Kali" --type headless   # no window
```


# Pause a machine


```bash
VBoxManage controlvm "Kali" pause
```


# Resume a paused machine

```bash
VBoxManage controlvm "Kali" resume
```


# Reset a machine immediately

```bash
VBoxManage controlvm "Kali" reset
```

# Power off a machine

`acpipowerbutton` is like pressing the power button: the guest shuts down cleanly. `poweroff` is like pulling the plug.

```bash
VBoxManage controlvm "Kali" acpipowerbutton
VBoxManage controlvm "Kali" poweroff
```


# Save a machine's state


```bash
VBoxManage controlvm "Kali" savestate
```


# Export virtual machines

You can export as many machines as you want into a single OVA:

```bash
VBoxManage export "s1_lan" "s1_dmz" -o S1.ova
```


# Shrink a machine's disk usage

Dynamic `.vdi` disks grow but never shrink by themselves. To compact every disk in a directory (with the machines powered off):

```bash
find . -type f -name "*.vdi" -exec VBoxManage modifymedium disk {} --compact \;
```

`--compact` only reclaims blocks that are zero, so first fill the free space inside the virtual machine with zeros: on Linux, for example, with `zerofree` on the unmounted partition or by writing a file of zeros (`dd if=/dev/zero of=/zero bs=4M; rm /zero`). `modifymedium` replaces the old `modifyhd`.


Source: [garron.me][Fuente1]

[Fuente1]: https://www.garron.me/en/go2linux/vboxmanage-control-and-manage-virtualbox-command-line.html
