---
title: Compartir y montar carpetas con Samba
description: Cómo compartir una carpeta con Samba en Linux y montarla desde otro equipo, de forma rápida para pruebas o de forma permanente con un fichero de credenciales
date: 2016-04-22
lastmod: 2026-12-17
slug: usos-de-samba
aliases:
  - /p/carpetas-compartidas-samba/
image: "/covers/linux.png"
tags:
  - samba
  - cifs
  - fstab
categories:
  - Linux
---

En este post veremos cómo compartir una carpeta con [Samba][samba] en un servidor Linux y cómo
montarla desde otro equipo Linux, tanto de forma rápida para pruebas como de forma permanente.

En los ejemplos el servidor es `192.168.0.10`, la carpeta compartida se llama `datos` y las
credenciales son `USERNAME` y `PASSWORD`, que habrá que sustituir por las nuestras.

## Servidor

Instalamos Samba:

- Debian/Ubuntu: `sudo apt install samba`
- Fedora: `sudo dnf install samba`

### Usuario

Samba tiene su propia base de datos de contraseñas, pero cada usuario de Samba tiene que existir
también en el sistema. Si solo lo vamos a usar para acceder a las carpetas compartidas, lo
creamos sin directorio personal y sin shell, de forma que no pueda iniciar sesión en el servidor:

```bash
sudo useradd -M -s /usr/sbin/nologin USERNAME
```

Le asignamos la contraseña de Samba y lo habilitamos:

```bash
sudo smbpasswd -a USERNAME
sudo smbpasswd -e USERNAME
```

Para listar los usuarios de Samba con todos sus datos:

```bash
sudo pdbedit -L -v
```

### Carpeta compartida

Creamos la carpeta y se la asignamos al usuario:

```bash
sudo mkdir -p /srv/samba/datos
sudo chown USERNAME: /srv/samba/datos
```

Añadimos la carpeta al final de `/etc/samba/smb.conf`:

```ini
[datos]
   path = /srv/samba/datos
   valid users = USERNAME
   read only = no
   browseable = yes
```

Comprobamos que la configuración no tiene errores con `testparm`, que además muestra la
configuración efectiva:

```bash
testparm /etc/samba/smb.conf
```

Y reiniciamos el servicio, que se llama `smbd` en Debian/Ubuntu y `smb` en Fedora:

```bash
sudo systemctl enable --now smbd    # Debian/Ubuntu
sudo systemctl enable --now smb     # Fedora
```

En Fedora, además, hay que abrir el firewall y etiquetar la carpeta para SELinux, ya que si no
Samba no podrá leerla aunque los permisos sean correctos:

```bash
sudo firewall-cmd --permanent --add-service=samba
sudo firewall-cmd --reload
sudo semanage fcontext -a -t samba_share_t "/srv/samba(/.*)?"
sudo restorecon -Rv /srv/samba
```

## Cliente

En el equipo que va a montar la carpeta necesitamos el paquete `cifs-utils` (`sudo apt install
cifs-utils` o `sudo dnf install cifs-utils`) y un punto de montaje:

```bash
sudo mkdir -p /mnt/datos
```

### Montaje rápido para pruebas

La forma más sencilla es pasar el usuario y la contraseña en el propio comando:

```bash
sudo mount -t cifs //192.168.0.10/datos /mnt/datos -o username=USERNAME,password=PASSWORD,vers=3.0
```

> Solo para pruebas: la contraseña queda guardada en el historial de la shell y la puede ver
> cualquier usuario del equipo con `ps` mientras se ejecuta el comando.

### Montaje permanente con un fichero de credenciales

Para montarla siempre, guardamos las credenciales en un fichero que solo pueda leer root:

```bash
sudo tee /root/.smbcredentials >/dev/null <<'EOF'
username=USERNAME
password=PASSWORD
EOF
sudo chmod 600 /root/.smbcredentials
```

Y añadimos la línea a `/etc/fstab`, indicando el usuario y grupo locales que serán dueños de los
ficheros montados (`id -u` e `id -g` nos dan los nuestros):

```
//192.168.0.10/datos  /mnt/datos  cifs  credentials=/root/.smbcredentials,uid=1000,gid=1000,vers=3.0,_netdev,nofail  0  0
```

- `_netdev`: espera a que la red esté disponible antes de montar.
- `nofail`: si el servidor no responde, el equipo arranca igualmente.
- `vers=3.0`: fuerza SMB 3, ya que SMB 1 es inseguro y está desactivado en las versiones actuales
  de Samba y Windows.

Por último, montamos todo lo que hay en `fstab` para comprobar que la línea es correcta:

```bash
sudo mount -a
df -h /mnt/datos
```

Fuente: [Ubuntu Wiki][ubuntu_wiki]

[samba]: https://www.samba.org/
[ubuntu_wiki]: https://web.archive.org/web/20260904091815/https://wiki.ubuntu.com/MountWindowsSharesPermanently
