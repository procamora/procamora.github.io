---
title: Uses of make
description: How to write a Makefile to compile a C project rebuilding only what has changed, and how to use make as a task runner with built-in help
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

In this post we will see the two most common uses of [make][make]: compiling a project while
rebuilding only what has changed, and grouping a project's commands (deploy, test, clean) in a
`Makefile` so we do not have to remember them.

## How it works

A `Makefile` is made up of rules with this format:

```make
target: dependencies
	recipe
```

make only runs the recipe if the target does not exist or if any dependency is newer than it,
comparing the files' modification times. The recipe's lines have to start with a **tab**, not
spaces; otherwise it fails with `missing separator`.

## Compiling a C project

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

- **Variables**: `CC`, `CFLAGS` and `OBJS` are defined once and used with `$(...)`; they can be
  overridden when calling make, for example `make CFLAGS="-g -O0"` for debugging.
- **Automatic variables**: `$@` is the target, `$^` all the dependencies and `$<` the first one.
- **Pattern rule**: `%.o: %.c lista.h` says how to get any `.o` from its `.c`, so if we change
  `lista.c` only `lista.o` and `programa` are rebuilt, and if we change `lista.h` everything is
  rebuilt.
- **.PHONY**: marks targets that are not files, so that `clean` runs even if a file with that
  name exists.

Running `make` with no arguments runs the first target in the file, in this case `programa`.

## As a task runner

Even if we are not compiling anything, a `Makefile` is a simple way to document and run a
project's commands: anyone who clones it sees the available tasks and runs them the same way.
For example, for an [OpenTofu][tofu] project:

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

- `make` shows the help, generated from each target's `##` comment.
- `make apply ENV=prod` runs `plan` first and then `apply`, since `plan` is a dependency. `?=`
  only sets the default value if the variable was not given on the command line or in the
  environment.
- `$$1` has a double `$` because make interprets the `$` before passing the command to the shell.
- The `@` before the command stops make from printing it before running it.

## Useful options

- **make -n**: shows the commands it would run, without running them.
- **make -j$(nproc)**: runs in parallel the rules that do not depend on each other.
- **make -B**: redoes all the targets even if they are up to date.
- **make -C DIR**: runs the `Makefile` of another directory, useful for a top-level `Makefile`
  that calls each module's own.

[make]: https://www.gnu.org/software/make/manual/make.html
[tofu]: https://opentofu.org/
