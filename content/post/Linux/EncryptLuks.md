---
title: Cifrar un disco con LUKS
description: LUKS es el estándar para cifrar discos en Linux. Guarda la configuración en la cabecera de la partición, así que el disco se puede llevar a otro equipo y abrirlo allí.
date: 2015-11-12
lastmod: 2026-12-17
slug: encryptluks
image: "/covers/linux.png"
tags:
  - linux
  - luks
  - cryptsetup
categories:
  - Linux
---


LUKS es el estándar para cifrar discos en Linux. A diferencia de otras soluciones, guarda la configuración necesaria en la cabecera de la partición, así que podemos llevarnos el disco a otro equipo y abrirlo allí sin más que la contraseña.

Voy a explicar cómo preparar un disco externo cifrado con LUKS2, el formato por defecto de `cryptsetup` desde la versión 2.1.

> Este artículo es de 2015 y lo he reescrito en 2026: el original usaba Debian 6 y LUKS1.

> **Cuidado:** `luksFormat` y `badblocks -w` borran todo el contenido de la partición. Comprueba dos veces el nombre del disco antes de ejecutarlos.


## 1. Instalar cryptsetup

```bash
sudo dnf install cryptsetup   # Fedora
sudo apt install cryptsetup   # Debian/Ubuntu
```

Las distribuciones actuales cargan el módulo `dm_crypt` cuando hace falta. Si quieres comprobarlo:

```bash
lsmod | grep dm_crypt
```


## 2. Preparar el disco

Localizamos el disco con `lsblk`. En mi caso es un disco externo, `sdX`, con una única partición, `sdX1`:

```bash
lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS
```

Si el disco no es nuevo, conviene comprobar antes que no tiene bloques defectuosos. `badblocks -w` escribe en todo el disco (borra los datos) y tarda varias horas:

```bash
sudo badblocks -s -w -b 4096 /dev/sdX1
```

En un SSD no tiene sentido: es mejor mirar su estado SMART con `sudo smartctl -a /dev/sdX`.


## 3. Cifrar la partición

```bash
sudo cryptsetup luksFormat --type luks2 /dev/sdX1
```

Pide escribir `YES` en mayúsculas y una contraseña. Con los valores por defecto se usa `aes-xts-plain64` para los datos y `argon2id` para derivar la clave de la contraseña. Podemos verlo en la cabecera:

```bash
sudo cryptsetup luksDump /dev/sdX1
```


## 4. Abrir la partición y crear el sistema de ficheros

Un volumen cifrado no se lee directamente: hay que abrirlo, y `cryptsetup` lo expone como un dispositivo en `/dev/mapper/`. En este ejemplo lo llamo `datos`:

```bash
sudo cryptsetup open /dev/sdX1 datos
sudo mkfs.ext4 /dev/mapper/datos
```


## 5. Montar y desmontar

```bash
sudo mkdir -p /mnt/datos
sudo mount /dev/mapper/datos /mnt/datos
```

Para desmontarlo y cerrarlo:

```bash
sudo umount /mnt/datos
sudo cryptsetup close datos
```


## 6. Montarlo al arrancar

Si queremos que el equipo pida la contraseña al arrancar y lo monte, necesitamos dos ficheros. Primero obtenemos el UUID de la partición cifrada (mejor que `/dev/sdX1`, que puede cambiar entre arranques):

```bash
sudo cryptsetup luksUUID /dev/sdX1
```

`/etc/crypttab` abre el volumen:

```
datos   UUID=<uuid>   none   luks,nofail
```

`/etc/fstab` lo monta:

```
/dev/mapper/datos   /mnt/datos   ext4   defaults,nofail   0   2
```

`nofail` evita que el arranque se quede bloqueado si el disco externo no está conectado. Para un disco interno se puede quitar.


## 7. Copia de la cabecera

Si la cabecera LUKS se estropea, los datos son irrecuperables aunque sepamos la contraseña. Conviene guardar una copia fuera del disco:

```bash
sudo cryptsetup luksHeaderBackup /dev/sdX1 --header-backup-file luks-header-datos.img
```

Esa copia abre el disco con la contraseña que tenía al hacerla, así que guárdala en un sitio seguro y renuévala si cambias la contraseña.

También podemos añadir una segunda contraseña de respaldo (LUKS2 admite hasta 32):

```bash
sudo cryptsetup luksAddKey /dev/sdX1
```


## Discos antiguos con LUKS1

Un disco cifrado con LUKS1 se puede pasar a LUKS2 sin perder los datos, con el volumen cerrado y **después** de copiar la cabecera:

```bash
sudo cryptsetup convert --type luks2 /dev/sdX1
```
