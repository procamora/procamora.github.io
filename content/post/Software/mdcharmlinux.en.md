---
title: Problem installing Mdcharm on Linux
description: When installing Mdcharm on Linux and running it I get this message.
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

When installing Mdcharm on Linux and running it I get this message.

`$ mdcharm`

*mdcharm: error while loading shared libraries: libhunspell.so: cannot open shared object file: No such file or directory*



It is fixed by installing these packages

```bash
sudo apt-get install libhunspell-1.3-0 libhunspell-dev
```
