---
title: Reducir el tamaño de un repositorio git
description: Cómo medir lo que ocupa un repositorio git, compactarlo, encontrar los ficheros más grandes del historial y eliminarlos con git filter-repo
date: 2019-04-27
lastmod: 2026-12-17
slug: reducir-tamano-repositorio-git
image: "/covers/software.png"
tags:
  - git
categories:
  - Software
---

En este post veremos cómo reducir lo que ocupa un repositorio git. Lo más habitual es que haya
crecido por binarios, copias de seguridad o ficheros generados que se subieron en algún momento,
ya que aunque se borren en un commit posterior siguen en el historial y cada clon los descarga.

## Medir

```bash
git count-objects -vH
```

`size-pack` es lo que ocupa el historial comprimido, que es lo que descarga un `git clone`.

## Compactar

```bash
git reflog expire --all --expire=now
git gc --prune=now --aggressive
```

- **reflog expire**: borra el registro local de por dónde han pasado las ramas, que mantiene vivos
  commits que ya no están en ninguna rama.
- **gc --prune=now**: elimina los objetos que no son accesibles y recomprime el resto;
  `--aggressive` comprime más a cambio de tardar bastante más.

Esto solo afecta a la copia local y no se puede deshacer: tras el `reflog expire` ya no podremos
recuperar con `git reflog` un commit perdido por un `reset` o un `rebase`. Si el repositorio
sigue ocupando mucho, el problema está en el historial.

## Encontrar los ficheros más grandes del historial

```bash
git rev-list --objects --all \
  | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' \
  | awk '$1 == "blob"' | sort -k3 -n -r | head -n 20
```

Muestra los 20 ficheros más grandes que hay en cualquier commit, con su tamaño en bytes y su
ruta, incluidos los que ya no existen en la rama actual.

## Eliminarlos del historial

[git filter-repo][filter-repo] reescribe el historial quitando los ficheros que le indiquemos. Es
la herramienta que recomienda la propia documentación de git en lugar de `git filter-branch`. Se
instala con `dnf install git-filter-repo`, `apt install git-filter-repo` o
`pip install git-filter-repo`, y por seguridad solo trabaja sobre un clon recién hecho:

```bash
git clone URL repo-limpio && cd repo-limpio

# Una ruta concreta (fichero o directorio)
git filter-repo --path backups/ --invert-paths

# O todos los ficheros de más de 10 MB
git filter-repo --strip-blobs-bigger-than 10M
```

Al terminar cambian los hashes de todos los commits afectados y `filter-repo` quita el remoto
`origin` para evitar un push accidental, por lo que hay que volver a añadirlo y forzar el push:

```bash
git remote add origin URL
git push --force --all
git push --force --tags
```

Antes de hacerlo hay que tener en cuenta lo siguiente:

- Es un cambio destructivo para todos los que trabajan con el repositorio: tienen que volver a
  clonarlo, ya que un `pull` sobre el historial antiguo vuelve a subir los ficheros borrados.
- Las ramas protegidas de GitHub o GitLab rechazan el `push --force` hasta que se desactive la
  protección.
- Si lo que se elimina es un secreto (contraseña, token, clave privada), reescribir el historial
  **no es suficiente**: cualquier clon, fork o caché anterior lo sigue teniendo, por lo que hay
  que revocarlo y generar uno nuevo.

## Evitar que vuelva a crecer

- **.gitignore** para ficheros generados, dependencias (`node_modules/`, `venv/`) y copias de
  seguridad.
- **[Git LFS][lfs]** para binarios que sí deben versionarse (imágenes, modelos, ISO): en el
  repositorio solo queda un puntero y el fichero va a un almacenamiento aparte.
- Si solo necesitamos el código y no el historial, el clon puede ser mucho más ligero:
  `git clone --depth 1 URL` descarga solo el último commit y
  `git clone --filter=blob:none URL` descarga los ficheros de commits antiguos solo cuando se
  necesitan.

[filter-repo]: https://github.com/newren/git-filter-repo
[lfs]: https://git-lfs.com/
