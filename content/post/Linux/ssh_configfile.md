---
title: Simplificar SSH con el fichero ~/.ssh/config
description: Cómo usar ~/.ssh/config para conectarnos con alias, usar varias claves (por ejemplo dos cuentas de GitHub), saltar por un bastión y poner opciones por defecto
date: 2015-12-20
lastmod: 2026-12-17
slug: ssh_configfile
image: "/covers/linux.png"
tags:
  - ssh
  - git
categories:
  - Linux
---

En este post veremos cómo usar el fichero `~/.ssh/config` para no tener que escribir cada vez
usuario, puerto, clave y dirección al conectarnos por SSH. Lo que definamos ahí lo usan también
`scp`, `rsync`, `sftp` y `git`, ya que todos llaman al cliente `ssh` por debajo.

## Alias de un servidor

En vez de `ssh -p 2222 -i ~/.ssh/id_ed25519 USERNAME@192.168.0.10`, definimos un bloque `Host`:

```
Host servidor
    HostName 192.168.0.10
    User USERNAME
    Port 2222
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

A partir de ahí basta con `ssh servidor` o `scp fichero servidor:/tmp/`.

`IdentitiesOnly yes` hace que solo se pruebe la clave indicada. Sin esta opción `ssh` prueba
también todas las claves cargadas en el agente, por lo que si tenemos muchas el servidor puede
cortar la conexión con `Too many authentication failures` antes de llegar a la correcta.

## Varias cuentas de GitHub

GitHub identifica la cuenta por la clave, por lo que si tenemos una cuenta personal y otra del
trabajo no podemos usar la misma clave en las dos. La solución es un alias por cuenta que apunte
al mismo `HostName`:

```
Host github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_personal
    IdentitiesOnly yes

Host github-trabajo
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_trabajo
    IdentitiesOnly yes
```

Los repositorios del trabajo se clonan con el alias en lugar de `github.com`:

```bash
git clone git@github-trabajo:ORG/REPO.git
```

Para un repositorio ya clonado basta con cambiar el remoto:
`git remote set-url origin git@github-trabajo:ORG/REPO.git`.

## Comodines y bastión

`Host` acepta comodines, lo que es útil para aplicar la misma configuración a una red entera. Si
las máquinas internas solo son accesibles a través de un bastión, `ProxyJump` hace el salto de
forma transparente:

```
Host bastion
    HostName 203.0.113.10
    User USERNAME

Host 10.0.*.*
    User root
    ProxyJump bastion
```

Con esto `ssh 10.0.1.20` se conecta primero a `bastion` y desde ahí a la máquina interna, sin
copiar ninguna clave privada al bastión. Para un salto puntual sin tocar el fichero existe
`ssh -J bastion root@10.0.1.20`.

## Opciones por defecto

Para cada opción `ssh` se queda con **el primer valor que encuentra**, recorriendo el fichero de
arriba abajo. Por este motivo los bloques concretos van arriba y `Host *` al final, para que sus
valores solo se apliquen cuando ningún bloque anterior los haya definido:

```
Host *
    ServerAliveInterval 60
    AddKeysToAgent yes
```

- **ServerAliveInterval**: envía un paquete cada 60 segundos para que un NAT o un firewall no
  corte las sesiones inactivas.
- **AddKeysToAgent**: añade la clave al agente la primera vez que se usa, por lo que la
  contraseña de la clave solo se pide una vez por sesión.

Si el fichero crece podemos dividirlo con `Include config.d/*` en la **primera línea**, ya que
todo lo que va después de un `Host` pertenece a ese bloque.

## Permisos y comprobación

Si otros usuarios pueden escribir en el fichero, `ssh` se niega a conectarse y muestra
`Bad owner or permissions on ~/.ssh/config`:

```bash
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

Para ver la configuración final que se aplicará a un host, sin llegar a conectarse:

```bash
ssh -G servidor | grep -E '^(hostname|user|port|identityfile|proxyjump) '
```

Todas las opciones están en el manual: [ssh_config(5)][man].

[man]: https://man.openbsd.org/ssh_config
