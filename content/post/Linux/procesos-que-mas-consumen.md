---
title: Procesos que más consumen memoria y CPU
description: Comandos para ver desde la terminal qué procesos, programas o servicios consumen más memoria y CPU en Linux, y cómo interpretar las cifras
date: 2015-12-15
lastmod: 2026-12-17
slug: procesos-que-mas-consumen
image: "/covers/linux.png"
tags:
  - ps
  - top
  - console
categories:
  - Linux
---

En este post veremos varios comandos para saber qué procesos consumen más memoria y CPU desde la
terminal, algo muy útil en servidores sin entorno gráfico o cuando la máquina va tan lenta que
solo responde por SSH.

## Con ps

Los 10 procesos que más memoria usan:

```bash
ps -eo pid,user,%cpu,%mem,rss,comm --sort=-rss | head -n 11
```

- **rss**: memoria física que usa el proceso, en KiB.
- **--sort=-rss**: ordena de mayor a menor; con `--sort=-%cpu` se ordena por CPU.

El `%CPU` de `ps` es la media desde que arrancó el proceso, no el consumo actual, por lo que un
proceso que lleva días en marcha y acaba de dispararse apenas destaca. Para el consumo del
momento es mejor `top`.

## Con top

```bash
top -o %MEM
```

Dentro de `top`, `M` ordena por memoria, `P` por CPU y `c` muestra el comando completo. Si
queremos el resultado en un script o guardarlo en un fichero, el modo batch hace una sola
captura:

```bash
top -b -n 1 -o %CPU | head -n 17
```

[htop][htop] y [btop][btop] muestran lo mismo de forma más visual y permiten matar procesos o
filtrar por usuario desde la propia interfaz.

## Por programa

Programas como Chrome o Firefox arrancan decenas de procesos, por lo que ninguno destaca por
separado aunque entre todos ocupen varios GB. Sumando la memoria por nombre de comando vemos el
total de cada programa:

```bash
ps -eo rss=,comm= | awk '{m[$2]+=$1} END {for (c in m) printf "%8.1f MiB  %s\n", m[c]/1024, c}' | sort -rn | head
```

La suma de RSS cuenta varias veces la memoria compartida entre procesos (librerías, memoria
compartida del navegador), por lo que el total sale por encima del real. [smem][smem] calcula el
**PSS**, que reparte la memoria compartida entre los procesos que la usan:

```bash
sudo smem -t -k -s pss -r | head
```

## Por servicio

En un servidor suele interesar más saber qué servicio consume que qué proceso.
`systemd-cgtop` muestra la CPU, memoria y E/S de cada servicio de systemd, sumando todos sus
procesos:

```bash
systemd-cgtop -m
```

Para un servicio concreto, `systemctl status SERVICE` muestra la memoria total en la línea
`Memory:`.

[htop]: https://htop.dev/
[btop]: https://github.com/aristocratos/btop
[smem]: https://www.selenic.com/smem/
