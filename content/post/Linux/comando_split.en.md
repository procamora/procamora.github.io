---
title: The split command
description: split is a Unix utility that splits a file into one or more smaller files.
date: 2015-12-21
lastmod: 2026-12-17
slug: split-command
image: "/covers/linux.png"
tags:
  - commands
  - split
  - console
categories:
  - Linux
---



split is a Unix utility that splits a file into one or more smaller files.

`Syntax: split [options] [input file] [output prefix]`

By default split writes output files of up to 1000 lines. They are named by appending aa, ab, ac, and so on to the output prefix; with no prefix, the default is x, giving xaa, xab, etc. If the input file is a dash (-), it reads from standard input.

To join the files back together, use cat.
```
$ split --help
Usage: split [OPTION]... [INPUT [PREFIX]]
Output fixed-size pieces of INPUT to PREFIXaa, PREFIXab, ...; default
size is 1000 lines, and default PREFIX is `x'.  With no INPUT, or when INPUT
is -, read standard input.

Mandatory arguments to long options are mandatory for short options too.
  -a, --suffix-length=N    use suffixes of length N (default 2)
  -b, --bytes=SIZE       put SIZE bytes per output file
  -C, --line-bytes=SIZE    put at most SIZE bytes of lines per output file
  -d, --numeric-suffixes   use numeric suffixes instead of alphabetic
  -e, --elide-empty-files do not generate empty output files with `-n'
      --filter=COMMAND    write to shell COMMAND; file name is $FILE
  -l, --lines=NUMBER       put NUMBER lines per output file
  -n, --number=CHUNKS     generate CHUNKS output files.  See below
  -u, --unbuffered        immediately copy input to output with `-n r/...'
      --verbose           print a diagnostic just before each
                            output file is opened
      --help     display this help and exit
      --version  output version information and exit

SIZE may be (or may be an integer optionally followed by) one of following:
KB 1000, K 1024, MB 1000*1000, M 1024*1024, and so on for G, T, P, E, Z, Y.

CHUNKS may be:
N       split into N files based on size of input
K/N     output Kth of N to stdout
l/N     split into N files without splitting lines
l/K/N   output Kth of N to stdout without splitting lines
r/N     like `l' but use round robin distribution
r/K/N   likewise but only output Kth of N to stdout
```




# Splitting

##### Split into 20 MB files
`split dict.lst -b 20MB`

Result:
```
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 xaa
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 xab
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 xac
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 xad
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 xae
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 xaf
```


##### Split into 20 MB files with a letter-suffixed name
`split dict.lst -b 20MB dict_`

Result:
```
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict_aa
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict_ab
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict_ac
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict_ad
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict_ae
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict_af
```


##### Split into 20 MB files with numeric suffixes
`split dict.lst -b 20MB -d dict`

Result:
```
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict00
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict01
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict02
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict03
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict04
-rw-rw-r-- 1 user user   20000000 Mar 12 20:48 dict05
```



##### Split every 20000 lines
`split dict.lst -l 20000`

Result:
```
-rw-rw-r-- 1 user user   1234567 Mar 12 20:48 xaa
-rw-rw-r-- 1 user user   1234567 Mar 12 20:48 xab
-rw-rw-r-- 1 user user   1234567 Mar 12 20:48 xac
-rw-rw-r-- 1 user user   1234567 Mar 12 20:48 xad
-rw-rw-r-- 1 user user   1234567 Mar 12 20:48 xae
-rw-rw-r-- 1 user user   1234567 Mar 12 20:48 xaf
```


# Joining

`cat` concatenates the pieces in alphabetical order, which is the order they were created in:

```bash
cat xa* > dict_joined.lst
```

> Make sure the pattern does not also match the output file: `cat dict* > dict.lst` would read `dict.lst` while writing it.

Source (Spanish): [hipertextual](https://web.archive.org/web/20160613031039/http://hipertextual.com:80/archivo/2010/04/comando-linux-split)
