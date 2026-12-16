---
title: Uso de dd
description: Copiar discos y particiones byte a byte con dd, y crear imágenes para copias de seguridad.
date: 2015-11-08
lastmod: 2026-12-17
slug: dd
image: "/covers/linux.png"
tags:
  - dd
categories:
  - Linux
---


La orden **dd** hace una copia exacta byte a byte.

> **Cuidado:** dd sobrescribe el destino sin preguntar. Comprueba con `lsblk` qué disco es cada uno antes de lanzarlo: confundir `if` (origen) con `of` (destino) borra el disco equivocado. El destino no debe estar montado.

Ejemplos (como root):

Clonar un disco duro:

```bash
dd if=/dev/sda of=/dev/sdb bs=4M status=progress conv=fsync
```

Clonar una partición:

```bash
dd if=/dev/sdc2 of=/dev/sda1 bs=4M status=progress conv=fsync
```

Crear una imagen de una partición o disco duro (buena opción para copias de seguridad):

```bash
dd if=/dev/sda1 of=/home/usuario/backup.img bs=4M status=progress
```

Y restaurarla:

```bash
dd if=/home/usuario/backup.img of=/dev/sda1 bs=4M status=progress conv=fsync
```

- `bs=4M` copia en bloques de 4 MiB; con el valor por defecto (512 bytes) es mucho más lento.
- `status=progress` muestra el progreso (antes se conseguía intercalando `pv`: `dd if=/dev/sda | pv | dd of=/dev/sdb`).
- `conv=fsync` escribe todo en el disco antes de terminar, para no dar la copia por hecha con datos aún en caché.

> La imagen es una copia en bruto (raw), no una ISO, aunque a veces se le pone esa extensión. Ocupa lo mismo que la partición entera, aunque esté casi vacía; si el espacio importa, se puede comprimir al vuelo: `dd if=/dev/sda1 bs=4M status=progress | gzip > backup.img.gz`.
