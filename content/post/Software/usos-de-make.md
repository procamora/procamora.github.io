---
title: Usos de make
description: Cómo escribir un Makefile para compilar un proyecto en C solo con lo que ha cambiado, y cómo usar make como lanzador de tareas con ayuda integrada
date: 2016-01-30
lastmod: 2026-12-17
slug: uso_make
image: "/covers/software.png"
tags:
  - make
  - c
categories:
  - Software
---

En este post veremos los dos usos más habituales de [make][make]: compilar un proyecto
recompilando solo lo que ha cambiado y agrupar en un `Makefile` los comandos de un proyecto
(desplegar, probar, limpiar) para no tener que recordarlos.

## Cómo funciona

Un `Makefile` está formado por reglas con este formato:

```make
objetivo: dependencias
	receta
```

make solo ejecuta la receta si el objetivo no existe o si alguna dependencia es más reciente que
él, comparando las fechas de modificación de los ficheros. Las líneas de la receta tienen que
empezar por un **tabulador**, no por espacios; si no, falla con `missing separator`.

## Compilar un proyecto en C

```make
CC     = gcc
CFLAGS = -Wall -Wextra -O2
OBJS   = main.o lista.o

programa: $(OBJS)
	$(CC) $(CFLAGS) -o $@ $^

%.o: %.c lista.h
	$(CC) $(CFLAGS) -c $<

.PHONY: clean
clean:
	rm -f programa $(OBJS)
```

- **Variables**: `CC`, `CFLAGS` y `OBJS` se definen una vez y se usan con `$(...)`; se pueden
  cambiar al llamar a make, por ejemplo `make CFLAGS="-g -O0"` para depurar.
- **Variables automáticas**: `$@` es el objetivo, `$^` todas las dependencias y `$<` la primera.
- **Regla de patrón**: `%.o: %.c lista.h` dice cómo obtener cualquier `.o` a partir de su `.c`,
  por lo que si modificamos `lista.c` solo se recompilan `lista.o` y `programa`, y si modificamos
  `lista.h` se recompila todo.
- **.PHONY**: marca los objetivos que no son ficheros, para que `clean` se ejecute aunque exista
  un fichero llamado así.

`make` sin argumentos ejecuta el primer objetivo del fichero, en este caso `programa`.

## Como lanzador de tareas

Aunque no compilemos nada, un `Makefile` es una forma sencilla de documentar y ejecutar los
comandos de un proyecto: cualquiera que lo clone ve las tareas disponibles y las ejecuta igual.
Por ejemplo, para un proyecto de [OpenTofu][tofu]:

```make
.DEFAULT_GOAL := help
ENV ?= dev

.PHONY: help plan apply

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  %-8s %s\n", $$1, $$2}'

plan: ## Plan the changes
	tofu plan -var-file=$(ENV).tfvars -out=plan.out

apply: plan ## Apply the saved plan
	tofu apply plan.out
```

- `make` muestra la ayuda, generada a partir de los comentarios `##` de cada objetivo.
- `make apply ENV=prod` ejecuta primero `plan` y después `apply`, ya que `plan` es una
  dependencia. `?=` solo asigna el valor por defecto si la variable no viene de la línea de
  comandos o del entorno.
- `$$1` lleva doble `$` porque make interpreta el `$` antes de pasar el comando a la shell.
- La `@` delante del comando evita que make lo imprima antes de ejecutarlo.

## Opciones útiles

- **make -n**: muestra los comandos que ejecutaría, sin ejecutarlos.
- **make -j$(nproc)**: ejecuta en paralelo las reglas que no dependen entre sí.
- **make -B**: rehace todos los objetivos aunque estén al día.
- **make -C DIR**: ejecuta el `Makefile` de otro directorio, útil para un `Makefile` raíz que
  llama a los de cada módulo.

[make]: https://www.gnu.org/software/make/manual/make.html
[tofu]: https://opentofu.org/
