---
title: Permitir ciertos comandos sudo como usuario normal
description: Cómo dar permiso a un usuario o grupo para ejecutar solo algunos comandos como root con sudo, sin abrirle la puerta a una shell de root
date: 2016-04-20
lastmod: 2026-12-17
slug: permitir-ciertos-comandos-sudo-como-usuario-normal
image: "/covers/linux.png"
tags:
  - sudo
  - hardening
categories:
  - Linux
---

En este post veremos cómo permitir que un usuario ejecute como root solo unos comandos concretos,
por ejemplo reiniciar un servicio o montar un disco, sin darle acceso completo con `sudo`. El
objetivo es aplicar el mínimo privilegio, pero una regla mal escrita puede acabar dando una shell
de root, por lo que también veremos los errores más habituales.

## Dónde poner las reglas

En lugar de editar `/etc/sudoers`, creamos un fichero por regla en `/etc/sudoers.d/`, que se
incluye automáticamente y es más fácil de gestionar con Ansible o de borrar después. Siempre se
edita con `visudo`, ya que comprueba la sintaxis antes de guardar: un error en un fichero de
sudoers puede dejarnos sin `sudo` en toda la máquina.

```bash
sudo visudo -f /etc/sudoers.d/nginx
```

Los ficheros de `/etc/sudoers.d/` cuyo nombre contiene un `.` o termina en `~` se ignoran, por
lo que `nginx.conf` no funcionaría.

## Formato de una regla

```
USERNAME ALL=(root) NOPASSWD: /usr/bin/systemctl restart nginx
```

- **USERNAME**: usuario al que se aplica; con `%` delante es un grupo (`%operadores`).
- **ALL**: máquinas en las que vale la regla; con un único sudoers por máquina siempre es `ALL`.
- **(root)**: usuario como el que se ejecuta el comando.
- **NOPASSWD:** no pide contraseña; útil para scripts, pero sin él `sudo` la pide.
- **Comando** con la ruta absoluta, que podemos obtener con `command -v systemctl`.

Para varios comandos los separamos con comas. El ejemplo del montaje de un CD para el grupo
`users` quedaría así:

```
%users ALL=(root) /usr/bin/mount /mnt/cdrom, /usr/bin/umount /mnt/cdrom
```

Una vez guardado, el usuario puede ver qué tiene permitido con `sudo -l`.

## Argumentos

Los argumentos que escribimos en la regla son los únicos permitidos:

| Regla | Qué permite |
|---|---|
| `/usr/bin/systemctl restart nginx` | Solo ese comando exacto |
| `/usr/bin/systemctl` | `systemctl` con **cualquier** argumento |
| `/usr/bin/systemctl ""` | `systemctl` sin argumentos |
| `/usr/bin/systemctl restart *` | `restart` de cualquier servicio, y más argumentos detrás |

Un comando sin argumentos o con comodines suele permitir mucho más de lo que pensamos: con
`systemctl` a secas el usuario puede parar cualquier servicio o activar uno propio, por lo que
conviene escribir siempre el comando completo.

## Comandos que dan una shell de root

Muchos programas permiten ejecutar otros comandos desde dentro, por lo que permitirlos con `sudo`
equivale a dar root. Algunos ejemplos:

- Editores y paginadores: `vim`, `nano`, `less`, `more` (`:!sh` en vim, `!sh` en less).
- `find` (`-exec`), `tar` (`--checkpoint-action`), `awk`, `python`, `perl`, `env`.
- Cualquier script que el usuario pueda modificar.

[GTFOBins][gtfobins] recoge cómo escalar privilegios con cada binario, y es lo primero que se
revisa en una auditoría o en un CTF tras ejecutar `sudo -l`.

Para editar un fichero de configuración como root no hay que permitir el editor, sino usar
`sudoedit`: el usuario edita una copia con su propio editor y sin privilegios, y `sudo` la
copia al destino al guardar.

```
USERNAME ALL=(root) sudoedit /etc/nginx/nginx.conf
```

## Comprobación

```bash
sudo visudo -c
sudo -l -U USERNAME
```

El primero valida la sintaxis de todos los ficheros y el segundo muestra, desde una cuenta con
permisos, los comandos que tiene permitidos el usuario.

[gtfobins]: https://gtfobins.github.io/
