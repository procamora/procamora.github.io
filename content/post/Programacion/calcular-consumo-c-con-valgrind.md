---
title: Calcular el consumo de memoria de un programa en C con Valgrind
description: Cómo usar Valgrind para detectar fugas de memoria en C con memcheck, medir el pico de memoria con massif y alternativas más rápidas como time y AddressSanitizer
date: 2016-12-25
lastmod: 2026-12-17
slug: calcular-consumo-c-con-valgrind
image: "/covers/programming.png"
tags:
  - valgrind
  - c
categories:
  - Programacion
---

En este post veremos cómo usar [Valgrind][valgrind] para saber cuánta memoria reserva un programa
en C, si la libera toda y cuál es su pico de consumo. Valgrind ejecuta el programa sobre una CPU
virtual e instrumenta cada acceso a memoria, por lo que no hace falta modificar el código, pero
el programa va bastante más lento (unas 20-30 veces con memcheck).

Se instala con `dnf install valgrind` o `apt install valgrind`. Para que los informes indiquen el
fichero y la línea, compilamos con símbolos de depuración y sin optimizaciones:

```bash
gcc -g -O0 -o leak leak.c
```

## Fugas de memoria con memcheck

Como ejemplo usamos un programa que pierde la referencia al primer bloque reservado:

```c
#include <stdlib.h>
#include <string.h>

int main(void) {
    char *buf = malloc(100);
    strcpy(buf, "hola");
    buf = malloc(50);   /* the first 100 bytes are lost */
    free(buf);
    return 0;
}
```

memcheck es la herramienta por defecto:

```bash
valgrind --leak-check=full --show-leak-kinds=all --track-origins=yes ./leak
```

Al final de la ejecución muestra un resumen del heap y el origen de cada fuga:

```
==12345== HEAP SUMMARY:
==12345==     in use at exit: 100 bytes in 1 blocks
==12345==   total heap usage: 2 allocs, 1 frees, 150 bytes allocated
==12345==
==12345== 100 bytes in 1 blocks are definitely lost in loss record 1 of 1
==12345==    at 0x...: malloc (vg_replace_malloc.c:...)
==12345==    by 0x...: main (leak.c:5)
```

- **total heap usage**: número de reservas y liberaciones y total de bytes reservados durante
  toda la ejecución; si `allocs` y `frees` no coinciden, algo no se ha liberado.
- **definitely lost**: memoria a la que ya no apunta nada, es decir, una fuga segura. La traza
  indica dónde se reservó (`leak.c:5`).
- **indirectly lost**: memoria a la que solo se llega desde un bloque perdido, por ejemplo los
  nodos de una lista cuya cabeza se ha perdido; se corrige al arreglar la fuga principal.
- **possibly lost**: solo hay punteros al interior del bloque; suele ser una fuga.
- **still reachable**: memoria que sigue apuntada al salir pero no se ha liberado; normalmente
  no es un problema.

`--track-origins=yes` indica además dónde se creó un valor sin inicializar cuando se usa, que es
otro de los errores que detecta memcheck junto con las lecturas y escrituras fuera de un bloque y
los `free` duplicados.

Para usarlo en integración continua, `--error-exitcode=1` hace que Valgrind termine con error si
encuentra algún problema.

## Pico de memoria con massif

memcheck dice cuánto se ha reservado en total, pero no cuánto se ha usado a la vez. Para eso está
massif, que toma instantáneas del heap durante la ejecución:

```bash
valgrind --tool=massif ./programa
ms_print massif.out.12345
```

`ms_print` dibuja un gráfico del consumo a lo largo del tiempo y detalla qué funciones tenían
reservada la memoria en el pico. Por defecto solo mide el heap; con `--stacks=yes` incluye la
pila, a cambio de ir aún más lento.

## Alternativas más rápidas

- **/usr/bin/time -v ./programa**: la línea `Maximum resident set size` da el pico de memoria
  física sin ralentizar el programa. Es el `time` de GNU, no el de la shell; en Fedora se instala
  con `dnf install time`.
- **AddressSanitizer**: compilando con `gcc -g -fsanitize=address` el propio programa detecta
  fugas y accesos fuera de un bloque, con una ralentización de unas 2 veces, por lo que es más
  práctico para ejecutar los tests en cada cambio. No se puede combinar con Valgrind.

[valgrind]: https://valgrind.org/docs/manual/quick-start.html
