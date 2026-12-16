---
title: Gestión de usuarios y grupos
description: Crear, modificar y borrar usuarios y grupos en Linux, con el ejemplo de un usuario que solo accede por FTP.
date: 2015-11-01
lastmod: 2026-12-17
slug: usuarios_grupos
image: "/covers/linux.png"
tags:
  - ftp
categories:
  - Linux
---


Como ejemplo, creamos un usuario que solo accede al servidor por FTP, sin poder iniciar sesión en una consola.

### Crear el usuario

```bash
sudo useradd -m -G ftp -d /home/ftp/rocky -s /sbin/nologin -c "Nombre y Apellidos" rocky
```

```
-m                     Crea el directorio personal
-G ftp                 El usuario pertenece al grupo ftp
-d /home/ftp/rocky     Directorio personal del usuario
-s /sbin/nologin       Shell del usuario; nologin impide iniciar sesión en consola
-c "Nombre y Apellidos" Comentario (nombre completo)
```

> Algunos servidores FTP solo aceptan usuarios cuyo shell aparezca en `/etc/shells`. Si es tu caso, añade `/sbin/nologin` a ese fichero en vez de darle al usuario un shell real.

### Asignar una contraseña

```bash
sudo passwd rocky
```


### Modificar un usuario

```bash
sudo usermod -s /bin/bash rocky
```

```
-c  Añade o modifica el comentario en /etc/passwd
-d  Cambia el directorio personal del usuario (con -m, mueve también su contenido)
-g  Cambia el grupo principal del usuario (GID)
-G  Establece los grupos secundarios, separados por comas
-a  Con -G, añade los grupos en vez de sustituirlos
-l  Cambia el nombre (login) del usuario
-L  Bloquea la cuenta del usuario
-s  Cambia el shell del usuario
-u  Cambia el UID del usuario
-U  Desbloquea una cuenta bloqueada con -L
```

> **Cuidado con `-G`:** sin `-a`, deja al usuario **solo** en los grupos indicados y le quita el resto. Para añadir un grupo: `sudo usermod -aG grupo usuario`.


### Borrar un usuario

```bash
sudo userdel nombre_usuario       # lo borra de /etc/passwd y /etc/shadow
sudo userdel -r nombre_usuario    # además borra su directorio personal y su buzón
sudo userdel -f nombre_usuario    # lo borra aunque tenga sesión iniciada
```


### Grupos

```bash
sudo groupadd nombre_grupo               # crear un grupo
sudo gpasswd -a usuario nombre_grupo     # añadir un usuario al grupo
sudo gpasswd -d usuario nombre_grupo     # quitarlo del grupo
groups usuario                           # ver los grupos de un usuario
```
