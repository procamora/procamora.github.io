---
title: Tips Git
description: Los pasos que repito con git para trabajar con una rama de desarrollo y otra de trabajo.
date: 2019-10-08
lastmod: 2026-12-17
slug: tips-git
image: "/covers/software.png"
tags:
  - git
  - linux
  - windows
  - consola
  - programacion
  - ramas
  - repositorio
categories:
  - Software
---





# Pasos iniciales para crear una rama local y remota de desarrollo y de trabajo


Creamos la rama de desarrollo

```bash
# Crear una rama local de desarrollo y movernos a ella
git checkout -b dev

# Crear rama remota de desarrollo
git push origin dev
```

Creamos la rama de trabajo

```bash
# Crear una rama local de trabajo y movernos a ella
git checkout -b watchdog

# Crear rama remota de trabajo
git push origin watchdog
```


# Pasos comunes de trabajo



```bash
#!/bin/bash

# Commit repositorio actual
git add .
git commit -m "subida script"
#git push origin watchdog  # con el commit en local ya se puede hacer el merge y subirlo directamente a dev

# Merge dev
git checkout dev
git pull origin dev
git merge watchdog
git push origin dev

# Eliminacion de rama y creación de nueva rama de trabajo
git branch -D watchdog
git push origin :watchdog
git checkout -b watchdog
git push origin watchdog
```




