---
title: Arrancar un script con el sistema usando systemd
description: Crear un servicio de systemd para que un script arranque con el sistema.
date: 2016-03-24
lastmod: 2026-12-17
slug: autorun-script-linux-systemd
image: "/covers/linux.png"
tags:
  - raspberrypi
  - systemd
categories:
  - Linux
---


Cómo hacer que un script (en el ejemplo, uno de Python en una Raspberry Pi) arranque con el sistema usando un servicio de systemd.


## Paso 1: Crear el fichero del servicio

Los servicios propios van en `/etc/systemd/system/`; `/lib/systemd/system/` es para los que instalan los paquetes.

```bash
sudo vim /etc/systemd/system/myscript.service
```


## Paso 2: Añadir el contenido al fichero

```ini
[Unit]
Description=My Script Service

[Service]
ExecStart=/usr/bin/python3 /home/pi/myscript.py
User=pi
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

- `User=pi`: el script se ejecuta con ese usuario, no como root.
- `Restart=on-failure`: si el script falla, systemd lo vuelve a lanzar.
- systemd no ejecuta `ExecStart` en un shell, así que no admite redirecciones como `> fichero.log 2>&1`. La salida del script va al journal (ver el paso 4); si se prefiere un fichero, se añade `StandardOutput=append:/home/pi/myscript.log` y `StandardError=inherit`.
- Si el script necesita red, añade en `[Unit]` las líneas `Wants=network-online.target` y `After=network-online.target`.


## Paso 3: Activar el servicio

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now myscript.service
```

`enable` hace que arranque con el sistema y `--now` lo arranca ya, sin reiniciar.


## Paso 4: Confirmar que el servicio está funcionando

```bash
systemctl status myscript.service
journalctl -u myscript.service -f    # salida del script
```


Fuentes: [raspberrypi][0] [archlinux][1]


[0]: http://www.raspberrypi-spy.co.uk/2015/10/how-to-autorun-a-python-script-on-boot-using-systemd/
[1]: https://wiki.archlinux.org/index.php/Systemd_%28Espa%C3%B1ol%29
