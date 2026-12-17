---
title: No se puede montar un disco NTFS en Linux
description: Qué hacer cuando Linux no monta un disco NTFS porque Windows lo dejó hibernado o con el sistema de ficheros sucio, o porque el disco tiene errores físicos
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

En este post veremos qué hacer cuando Linux se niega a montar un disco NTFS. Hay dos causas muy
distintas y conviene identificar cuál es antes de intentar repararlo, ya que en un disco que está
fallando cualquier reparación puede empeorar la pérdida de datos.

## Identificar el error

El mensaje del montaje y las últimas líneas del kernel suelen indicar la causa:

```bash
sudo mount /dev/sdX1 /mnt
sudo dmesg | tail -n 20
```

- **Windows is hibernated, refused to mount** o **The disk contains an unclean file system**:
  Windows no cerró el sistema de ficheros correctamente.
- **Error de entrada/salida** (`Input/output error`), como `Failed to read NTFS $Bitmap`, y
  errores de lectura de `sdX` en `dmesg`: el problema es el propio disco.

## Windows dejó el disco sucio

Es lo más habitual en discos internos con arranque dual, o en discos externos desconectados sin
expulsarlos. Desde Windows 8 el **inicio rápido** hace que apagar sea en realidad hibernar, por
lo que el disco queda bloqueado para otros sistemas.

La solución correcta es arrancar Windows y apagarlo del todo, o desactivar la hibernación
desde una consola de administrador, y revisar el disco:

```
powercfg /h off
chkdsk /f X:
```

Si no tenemos Windows a mano, `ntfsfix` (paquete `ntfs-3g`) corrige algunos errores básicos y
marca el volumen para que Windows lo revise en el siguiente arranque. No sustituye a `chkdsk`:

```bash
sudo ntfsfix /dev/sdX1
```

Si solo necesitamos leer los datos, podemos montarlo en solo lectura con el driver `ntfs3` del
kernel (desde la versión 5.15), forzando el montaje aunque esté marcado como sucio:

```bash
sudo mount -t ntfs3 -o ro,force /dev/sdX1 /mnt
```

## El disco tiene errores físicos

Si hay errores de entrada/salida, lo primero es revisar el estado SMART del disco (paquete
`smartmontools`):

```bash
sudo smartctl -a /dev/sdX
```

Valores distintos de cero en `Reallocated_Sector_Ct`, `Current_Pending_Sector` u
`Offline_Uncorrectable` indican que el disco está fallando. En ese caso no hay que ejecutar
`chkdsk` ni `ntfsfix` sobre él, ya que cada lectura puede degradarlo más y la reparación puede
dar por perdidos ficheros que aún eran recuperables.

Lo primero es sacar una imagen con [GNU ddrescue][ddrescue], que copia primero las zonas que se
leen bien y después reintenta las dañadas, guardando el progreso en un fichero de mapa para poder
continuar si se interrumpe:

```bash
sudo ddrescue -n /dev/sdX disco.img disco.map
sudo ddrescue -r3 /dev/sdX disco.img disco.map
```

Después trabajamos siempre sobre la imagen, por ejemplo montándola en solo lectura
(`sudo mount -o ro,loop,offset=...`) o abriéndola con `testdisk` o `photorec` para recuperar
ficheros, y el disco original se retira.

[ddrescue]: https://www.gnu.org/software/ddrescue/
