---
title: Measuring the memory usage of a C program with Valgrind
description: How to use Valgrind to find memory leaks in C with memcheck, measure peak memory with massif, and faster alternatives such as time and AddressSanitizer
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

In this post we will see how to use [Valgrind][valgrind] to find out how much memory a C program
allocates, whether it frees all of it and what its peak usage is. Valgrind runs the program on a
virtual CPU and instruments every memory access, so the code does not need to be changed, but the
program runs a lot slower (around 20-30 times with memcheck).

It is installed with `dnf install valgrind` or `apt install valgrind`. For the reports to show the
file and line, we compile with debug symbols and without optimisations:

```bash
gcc -g -O0 -o leak leak.c
```

## Memory leaks with memcheck

As an example we use a program that loses the reference to the first allocated block:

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

memcheck is the default tool:

```bash
valgrind --leak-check=full --show-leak-kinds=all --track-origins=yes ./leak
```

At the end of the run it shows a heap summary and where each leak comes from:

```
==12345== HEAP SUMMARY:
==12345==     in use at exit: 100 bytes in 1 blocks
==12345==   total heap usage: 2 allocs, 1 frees, 150 bytes allocated
==12345==
==12345== 100 bytes in 1 blocks are definitely lost in loss record 1 of 1
==12345==    at 0x...: malloc (vg_replace_malloc.c:...)
==12345==    by 0x...: main (leak.c:5)
```

- **total heap usage**: number of allocations and frees, and total bytes allocated during the
  whole run; if `allocs` and `frees` do not match, something has not been freed.
- **definitely lost**: memory nothing points to any more, that is, a certain leak. The trace
  shows where it was allocated (`leak.c:5`).
- **indirectly lost**: memory only reachable from a lost block, for example the nodes of a list
  whose head has been lost; it is fixed by fixing the main leak.
- **possibly lost**: there are only pointers into the middle of the block; it is usually a leak.
- **still reachable**: memory still pointed to at exit but not freed; usually not a problem.

`--track-origins=yes` also shows where an uninitialised value was created when it is used, which
is another of the errors memcheck finds, together with reads and writes outside a block and
double `free` calls.

To use it in continuous integration, `--error-exitcode=1` makes Valgrind exit with an error if it
finds any problem.

## Peak memory with massif

memcheck tells us how much was allocated in total, but not how much was in use at the same time.
That is what massif is for: it takes snapshots of the heap during the run:

```bash
valgrind --tool=massif ./programa
ms_print massif.out.12345
```

`ms_print` draws a graph of memory usage over time and details which functions held the memory at
the peak. By default it only measures the heap; with `--stacks=yes` it includes the stack, at the
cost of running even slower.

## Faster alternatives

- **/usr/bin/time -v ./programa**: the `Maximum resident set size` line gives the peak physical
  memory without slowing the program down. It is GNU `time`, not the shell one; on Fedora it is
  installed with `dnf install time`.
- **AddressSanitizer**: compiling with `gcc -g -fsanitize=address`, the program itself detects
  leaks and out-of-bounds accesses, with a slowdown of around 2 times, so it is more practical
  for running the tests on every change. It cannot be combined with Valgrind.

[valgrind]: https://valgrind.org/docs/manual/quick-start.html
