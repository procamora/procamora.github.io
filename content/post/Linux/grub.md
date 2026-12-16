---
title: Modificar y recuperar el grub
description: Cambiar la imagen de fondo de GRUB y recuperar el arranque desde un USB live cuando otro sistema lo ha sobrescrito.
date: 2015-11-13
lastmod: 2026-12-17
slug: grub
image: "/covers/linux.png"
tags:
  - grub
categories:
  - Linux
---

> Este artículo es de 2015 (Ubuntu 9.10 y GRUB en el MBR) y lo he actualizado en 2026. Los comandos son de Debian/Ubuntu; en Fedora el equivalente de `update-grub` es `sudo grub2-mkconfig -o /boot/grub2/grub.cfg`.


## Cambiar la imagen de fondo

La configuración de GRUB se edita en `/etc/default/grub`, no en `/boot/grub/grub.cfg`, que se regenera. Para poner una imagen de fondo:

```bash
GRUB_BACKGROUND="/usr/share/images/grub/fondo.png"
```

Conviene que la imagen tenga la misma resolución que la pantalla de GRUB (`GRUB_GFXMODE`, por ejemplo `1024x768`).

Después regeneramos la configuración:

```bash
sudo update-grub
```

`update-grub` es un atajo de `sudo grub-mkconfig -o /boot/grub/grub.cfg`.


## Recuperar el arranque de GRUB

El caso típico: instalamos Windows u otro sistema después de Linux y ya no aparece el menú de GRUB. Se arregla desde una distribución en modo live (un USB de Ubuntu, por ejemplo) reinstalando GRUB en el sistema instalado.

Arrancamos el USB live y abrimos una terminal. Vemos las particiones de los discos:

```bash
lsblk -f
```

Localizamos la partición raíz de nuestro Linux (en el ejemplo, `/dev/sda2`) y la montamos en `/mnt`:

```bash
sudo mount /dev/sda2 /mnt
```

Si el equipo arranca en modo **UEFI**, montamos también la partición EFI (una partición FAT32 pequeña, normalmente la primera; aquí `/dev/sda1`):

```bash
sudo mount /dev/sda1 /mnt/boot/efi
```

Montamos los sistemas de ficheros que necesita GRUB y entramos con chroot en nuestro sistema:

```bash
for d in dev proc sys run; do sudo mount --rbind /$d /mnt/$d; done
sudo chroot /mnt
```

Reinstalamos GRUB. Con **UEFI**:

```bash
grub-install --target=x86_64-efi --efi-directory=/boot/efi
```

Con **BIOS** (MBR), indicando el disco, no la partición (`/dev/sda`, no `/dev/sda1`):

```bash
grub-install --recheck /dev/sda
```

Y regeneramos el menú, que detecta también los demás sistemas instalados:

```bash
update-grub
```

> Si no detecta Windows, desde GRUB 2.06 hay que activar `os-prober` añadiendo `GRUB_DISABLE_OS_PROBER=false` a `/etc/default/grub` y volver a ejecutar `update-grub`.

Salimos del chroot (`exit`) y reiniciamos.
