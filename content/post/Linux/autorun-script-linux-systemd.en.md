---
title: Run a script at boot with systemd
description: Create a systemd service so a script starts at boot.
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


How to make a script (here, a Python script on a Raspberry Pi) start at boot with a systemd service.


## Step 1: Create the service file

Your own services go in `/etc/systemd/system/`; `/lib/systemd/system/` is for the ones packages install.

```bash
sudo vim /etc/systemd/system/myscript.service
```


## Step 2: Add the content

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

- `User=pi`: the script runs as that user, not as root.
- `Restart=on-failure`: if the script fails, systemd starts it again.
- systemd does not run `ExecStart` through a shell, so redirections such as `> file.log 2>&1` do not work. The script's output goes to the journal (see step 4); if you prefer a file, add `StandardOutput=append:/home/pi/myscript.log` and `StandardError=inherit`.
- If the script needs the network, add `Wants=network-online.target` and `After=network-online.target` under `[Unit]`.


## Step 3: Enable the service

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now myscript.service
```

`enable` starts it at boot and `--now` starts it right away, without rebooting.


## Step 4: Check that the service is running

```bash
systemctl status myscript.service
journalctl -u myscript.service -f    # script output
```


Sources: [raspberrypi][0] [Arch Linux wiki][1]


[0]: http://www.raspberrypi-spy.co.uk/2015/10/how-to-autorun-a-python-script-on-boot-using-systemd/
[1]: https://wiki.archlinux.org/title/Systemd
