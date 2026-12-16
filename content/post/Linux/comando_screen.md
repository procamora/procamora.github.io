---
title: Uso de Screen
description: Uso basico de screen en linux
date: 2015-12-06
lastmod: 2026-12-17
slug: comando_screen
image: "/covers/linux.png"
tags:
  - screen
  - console
categories:
  - Linux
---

GNU Screen es una herramienta destinada a la terminal de Linux con la que se puede crear y manejar varias sesiones y programas de manera simultanea desde una sola terminal.

Pero además, permite cerrar la terminal y volverse a conectar a la sesión de screen que conservará las "terminales virtuales" que tuviéramos abiertas.


Instalar: `sudo apt install screen` (Debian/Ubuntu) o `sudo dnf install screen` (Fedora)


### Opciones básicas
```
-S sockname  Da nombre a la sesión [pid].sockname.
-ls          Lista las sesiones abiertas de screen.
-r           Reattach a un sesión. Es posible especificar el nombre ej: screen -r sockname
-t título    Permite dar un título a una ventana.
```
Ejemplo: `screen -S NombreSesion -t NombreVentana`


### Manejo de las ventanas

```bash
[Ctrl]+[A],[C]         Nos permite abrir más terminales virtuales
[Ctrl]+[A],[N]         Nos permite cambiar de una terminal a otra
[Ctrl]+[A],[Shift]+[A] Nos permite renombrar el terminal, por defecto todos se llaman bash

[Ctrl]+[A],[D]         Nos permite cerrar la terminal sin cerrar los procesos que se están ejecutando
[Ctrl]+[D]             Cierra la terminal, si es la única que tenemos abierta, sale de screen

[Ctrl]+[A],[x]         Bloquea la sesión hasta introducir la contraseña del usuario

[Ctrl]+[A],[?]         Nos muestra las combinaciones de teclas
```

### Ejemplo de uso

El caso típico: lanzar un proceso largo en un servidor y poder cerrar la conexión SSH sin que se corte.

```bash
screen -S copia            # crea una sesión llamada copia
rsync -av /datos/ /backup/ # lanzamos el proceso
# [Ctrl]+[A],[D] para salir sin cerrarlo

screen -ls                 # más tarde, listamos las sesiones
screen -r copia            # y volvemos a la sesión
```



Fuentes: [0][0] [1][1]

[0]: http://www.muylinux.com/2009/01/05/gestion-remota-desconectando
[1]: https://dreyacosta.com/jugando-con-screen-un-manejador-de-sesiones-linux/
