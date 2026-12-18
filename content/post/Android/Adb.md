---
title: Comandos básicos de adb y fastboot
description: Comandos de adb y fastboot para gestionar un móvil Android desde Linux, desbloquear el bootloader y flashear imágenes de fábrica sin perder los datos
date: 2015-09-09T11:11:00
lastmod: 2026-12-17
slug: "Uso-de-adb"
image: "/covers/android.png"
tags:
  - android
  - adb
  - linux
  - consola
  - fastboot
categories:
  - Android
---

En este post veremos los comandos de `adb` y `fastboot` más útiles para gestionar un móvil
Android desde Linux:

- **adb** (Android Debug Bridge): se comunica con el móvil mientras Android está en marcha, ya
  sea para abrir una shell, copiar ficheros, instalar aplicaciones o ver los logs.
- **fastboot**: se comunica con el bootloader, es decir, con el móvil apagado en modo fastboot, y
  sirve para desbloquearlo y flashear particiones.

## Instalación y conexión

```bash
sudo dnf install android-tools    # Fedora
sudo apt install adb fastboot     # Debian/Ubuntu
```

En el móvil hay que activar las opciones de desarrollador (pulsar 7 veces sobre el número de
compilación en Ajustes > Información del teléfono) y dentro de ellas la **depuración USB**. Al
conectarlo por USB el móvil pide aceptar la clave del ordenador:

```bash
adb devices
```

Si aparece `unauthorized` falta aceptar la clave en el móvil, y si aparece `no permissions`
faltan las reglas de udev, que en Debian/Ubuntu instala el paquete
`android-sdk-platform-tools-common`.

## adb

| Comando | Para qué |
|---|---|
| `adb shell` | Shell en el móvil |
| `adb push fichero /sdcard/` | Copiar un fichero al móvil |
| `adb pull /sdcard/DCIM/ .` | Copiar del móvil al ordenador |
| `adb install -r app.apk` | Instalar o actualizar una aplicación |
| `adb logcat` | Ver los logs del sistema en tiempo real |
| `adb exec-out screencap -p > captura.png` | Captura de pantalla |
| `adb shell pm list packages` | Listar las aplicaciones instaladas |
| `adb shell pm uninstall --user 0 PACKAGE` | Desinstalar una aplicación del sistema para nuestro usuario, sin root |

El último es útil para quitar aplicaciones preinstaladas por el fabricante. No borra el APK de la
partición del sistema, por lo que se puede recuperar con
`adb shell cmd package install-existing PACKAGE`.

Desde Android 11 también podemos conectarnos por Wi-Fi sin cable, activando **depuración
inalámbrica** y usando el código de vinculación que muestra el móvil:

```bash
adb pair HOST:PORT
adb connect HOST:PORT
```

## Modos de arranque

```bash
adb reboot bootloader     # Android -> fastboot
adb reboot recovery       # Android -> recovery
fastboot reboot           # fastboot -> Android
fastboot reboot bootloader
fastboot devices
```

## Desbloquear el bootloader

Para flashear una ROM o un recovery distinto al de fábrica hay que desbloquear el bootloader. Antes
hay que activar **Desbloqueo OEM** en las opciones de desarrollador:

```bash
fastboot flashing unlock    # dispositivos actuales
fastboot oem unlock         # dispositivos antiguos
```

Desbloquear **borra todos los datos** del móvil. Además, con el bootloader desbloqueado
cualquiera con acceso físico puede flashear otro sistema y saltarse el arranque verificado, por
lo que si volvemos a la ROM de fábrica conviene bloquearlo de nuevo con `fastboot flashing lock`.
Bloquearlo con una ROM no oficial puede dejar el móvil sin arrancar.

## Flashear una imagen de fábrica

Las imágenes de fábrica de los Pixel incluyen un script `flash-all.sh` que flashea bootloader,
radio y sistema. Por defecto llama a `fastboot -w update`, y `-w` **borra los datos**: si
queremos actualizar o reparar el sistema conservándolos, basta con quitar `-w` del script antes
de ejecutarlo.

También podemos flashear o arrancar particiones sueltas:

```bash
fastboot flash boot boot.img
fastboot boot recovery.img    # arranca la imagen una vez, sin flashearla
```

`fastboot boot` es útil para probar un recovery como TWRP sin sustituir el de fábrica.
