---
title: Problema al instalar Mdcharm en linux
description: Al instalar Mdcharm en linux y ejecutarlo obtengo este mensaje.
date: 2015-12-26
lastmod: 2015-12-26
slug: mdcharmlinux
image: "/covers/software.png"
tags:
  - consola
  - mdcharm
categories:
  - Software
---

Al instalar Mdcharm en linux y ejecutarlo obtengo este mensaje.

`$ mdcharm`

*mdcharm: error while loading shared libraries: libhunspell.so: cannot open shared object file: No such file or directory*



se soluciona instalando estos paquetes

```bash
sudo apt-get install libhunspell-1.3-0 libhunspell-dev
```

