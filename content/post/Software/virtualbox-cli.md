---
title: Virtualbox cli
description: Gestionar máquinas virtuales de VirtualBox desde la terminal con VBoxManage.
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


# Listar máquinas virtuales

```bash
VBoxManage list vms
```


```
"FedoraServer" {e5cfa75c-0145-4de8-94ca-fa3357563d6a}
"win7_drive_UNI" {be4acbeb-3920-4ada-9d39-00c27adc785c}
"Kali" {f355d814-0561-49ea-90a2-71d9124d2957}
```


# Arrancar una máquina

Se puede arrancar una máquina virtual con su nombre o con su identificador. Con `--type headless` arranca sin ventana, útil en un servidor.


```bash
VBoxManage startvm "Kali"
VBoxManage startvm f355d814-0561-49ea-90a2-71d9124d2957
VBoxManage startvm "Kali" --type headless   # sin ventana
```


# Pausar una máquina


```bash
VBoxManage controlvm "Kali" pause
```


# Reanudar una máquina pausada

```bash
VBoxManage controlvm "Kali" resume
```


# Reiniciar una máquina inmediatamente

```bash
VBoxManage controlvm "Kali" reset
```

# Apagar una máquina

`acpipowerbutton` equivale a pulsar el botón de apagado: el sistema invitado se apaga de forma ordenada. `poweroff` equivale a desenchufarla.

```bash
VBoxManage controlvm "Kali" acpipowerbutton
VBoxManage controlvm "Kali" poweroff
```


# Guardar el estado de una máquina


```bash
VBoxManage controlvm "Kali" savestate
```


# Exportar máquinas virtuales

Se pueden exportar en un único ova todas las máquinas que se deseen:

```bash
VBoxManage export "s1_lan" "s1_dmz" -o S1.ova
```


# Reducir el tamaño que ocupa en disco la máquina

Los discos `.vdi` dinámicos crecen pero no se reducen solos. Para compactar todos los de un directorio (con las máquinas apagadas):

```bash
find . -type f -name "*.vdi" -exec VBoxManage modifymedium disk {} --compact \;
```

`--compact` solo recupera los bloques que están a cero, así que antes hay que rellenar con ceros el espacio libre dentro de la máquina virtual: en Linux, por ejemplo, con `zerofree` sobre la partición desmontada o creando un fichero de ceros (`dd if=/dev/zero of=/cero bs=4M; rm /cero`). `modifymedium` sustituye al antiguo `modifyhd`.


Fuente: [garron.me][Fuente1]

[Fuente1]: https://www.garron.me/en/go2linux/vboxmanage-control-and-manage-virtualbox-command-line.html
