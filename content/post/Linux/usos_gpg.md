---
title: Uso de gpg
description: Comandos básicos de GnuPG para crear claves, intercambiarlas, cifrar, firmar y descifrar ficheros.
date: 2015-11-28
lastmod: 2026-12-17
slug: usos_gpg
image: "/covers/linux.png"
tags:
  - gpg
categories:
  - Linux
---


Comandos básicos de GnuPG (`gpg`) para crear un par de claves, intercambiarlas con otras personas y cifrar, firmar y descifrar ficheros.

> Este artículo es de 2015 y lo he revisado en 2026. Todos los comandos van **sin `sudo`**: cada usuario tiene su propio llavero en `~/.gnupg`, y con `sudo` estarías usando el de root.


## Crear un par de claves

Generamos nuestro par de claves (pública y privada):

```bash
gpg --full-generate-key
```

Las versiones actuales de GnuPG proponen por defecto claves de curva elíptica (ed25519/cv25519), que son una buena elección. Pide nombre, correo, caducidad y una frase de paso para proteger la clave privada.

Al crearla, GnuPG genera también un certificado de revocación en `~/.gnupg/openpgp-revocs.d/`. Guárdalo aparte: sirve para invalidar la clave si la pierdes o te la roban.


## Exportar e importar claves

Exportamos nuestra clave pública en formato texto (`--armor`) para dársela a quien vaya a cifrarnos ficheros:

```bash
gpg --armor --export UID > public-key.asc
```

`UID` puede ser el correo, el nombre o el identificador de la clave.

Para importar la clave pública de otra persona:

```bash
gpg --import public-key.asc
```

Antes de fiarnos de una clave importada, comprobamos su huella con su dueño por otro canal (en persona, por teléfono…):

```bash
gpg --fingerprint UID
```

Si coincide, la firmamos para indicar que la hemos verificado:

```bash
gpg --sign-key UID
```

Para hacer una copia de seguridad de nuestra clave privada:

```bash
gpg --armor --export-secret-keys UID > private-key.asc
```

Este fichero es la clave privada: guárdalo cifrado y fuera del equipo, nunca junto a los datos que protege.


## Cifrar y descifrar

Para firmar (`--sign`) y cifrar (`--encrypt`) un fichero para un destinatario (`-r`), con salida en texto (`--armor`):

```bash
gpg --sign --encrypt --armor -r UID test.txt
```

Genera `test.txt.asc`. Pide la frase de paso de nuestra clave privada, que hace falta para firmar.

Para descifrarlo:

```bash
gpg --output salida.txt --decrypt test.txt.asc
```

Podemos descifrar cualquier fichero cifrado con nuestra clave pública, venga del equipo que venga: solo hace falta nuestra clave privada.

Si solo queremos proteger un fichero con una contraseña, sin claves, existe el cifrado simétrico:

```bash
gpg --symmetric test.txt
```


## Gestión de claves

Listar las claves públicas y privadas del llavero:

```bash
gpg --list-keys
gpg --list-secret-keys
```

Borrar una clave del llavero (si es nuestra, primero hay que borrar la privada):

```bash
gpg --delete-secret-keys 'test@test.com'
gpg --delete-keys 'test@test.com'
```
