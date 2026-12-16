---
title: Using rsync
description: rsync options and examples to sync files and directories locally or with another machine.
date: 2015-12-03
lastmod: 2026-12-17
slug: rsync-usage
image: "/covers/linux.png"
tags:
  - rsync
  - command
categories:
  - Linux
---


rsync is a tool to sync the files and directories stored in one place with another, transferring as little data as possible.

### Usage

`rsync [OPTION] SRC DEST`

### Basic options
```
-r: Recursive mode.
-l: Keeps symbolic links.
-p: Keeps permissions on files and subdirectories.
-t: Keeps times and dates.
-g: Keeps the group.
-o: Keeps the owner.
-D: Keeps device files (root).
-a: Archive mode. (-a is the same as -rlptgoD).

-t: Preserves the modification times of the files being transferred.
-q: Suppresses every non-error message; the opposite of -v.
-d: Copies the files in a directory without recursing into subdirectories.
-l: Copies symlinks as symlinks.
-L: Copies the file a symlink points to instead of the symlink.
-W: Copies whole files, without the delta-transfer algorithm (which only sends the changed parts).
-h: Shows rsync's figures in a human-readable format (K, M, G).
-m: Does not send empty directories.
-z: Compresses data during the transfer.
-n: Simulates the run without changing anything (--dry-run), to see what the command would do.

--update:   Does not overwrite destination files that are newer than the source
--progress: Shows the progress of the files being transferred.
--delete:   Deletes destination files that no longer exist in the source (sync)

--exclude=PATTERN:   Exclude files matching PATTERN
--exclude-from=FILE: Read exclude patterns from FILE
--include=PATTERN:   Do not exclude files matching PATTERN
--include-from=FILE: Read include patterns from FILE
--files-from=FILE:   Transfer the files listed in FILE

```

#### include-from
    + means include
    - means exclude
    / matches the directory /
    /* matches every file in /
    /** matches every file and directory under /
    /*** matches every file and directory under /, and / itself
    the final - * excludes everything not included so far

```
+ */
+ /etc/ssh/*
+ /var/log/*
- *
```
#### exclude-from
```
*.lnk
*.regtrans-ms
*.DAT*
*.dat*
*.LOG*
*.log*
```

### Local machine to remote machine

Copy files showing the progress of each one.
```bash
rsync -avz --progress /tmp/ user@server.com:/home/pi/algo/
```

Copy files smaller than 10 MB and larger than 1 MB.
```bash
rsync -avz --max-size='10240k' --min-size='1024k' ~/Documents user@server.com:/home/pi/algo/
```

### Remote machine to local machine

Copy only .zip files. Order matters: rsync applies the first rule that matches, so first include directories (`*/`, so it can walk them) and .zip files, and exclude everything else at the end.
```bash
rsync -avz --include='*/' --include='*.zip' --exclude='*' user@server.com:/home/pi/algo/ /media/hd2/mibackup
```

With a remote machine, rsync uses ssh by default, so the data travels encrypted. `-e` sets it explicitly or passes options to ssh:
```bash
rsync -avz -e ssh user@server.com:/home/pi/algo/ /media/hd2/mibackup/
```

### Local
The one I use most: archive mode to sync directories, progress for each file, human-readable figures and no empty directories. The paths are Windows paths under Cygwin.
```bash
rsync -av -hm --delete --progress --exclude-from 'exclude.txt' "/cygdrive/c/Users/" /cygdrive/l/BackUp/
```


### rsync with a private key
To use a specific SSH key, pass it to ssh with `-e`:
```bash
rsync -avz -e "ssh -i ~/.ssh/id_ed25519" /tmp/ user@server.com:/home/pi/algo/
```
To automate copies with a key without a passphrase, restrict on the server what that key can do ([example with `command=` in authorized_keys](http://troy.jdmz.net/rsync/index.html)).

## Important
1. A trailing slash on the source directory changes the result:

    ```bash
    rsync -av /src/foo /dest     # copies the directory foo: creates /dest/foo
    rsync -av /src/foo/ /dest    # copies the contents of foo straight into /dest
    ```

2. On Windows, instead of `C:\` write `/cygdrive/c/`.

3. Always use absolute paths.

4. Run with `-n` before any command with `--delete`, to see what it would delete without deleting anything.

Sources (Spanish): [0][0] [1][1]

[0]: http://blog.elhacker.net/2014/02/ejemplos-rsync-para-hacer-copias-de-seguridad-remotas-backup.html
[1]: https://web.archive.org/web/20210731032335/http://www.vicente-navarro.com/blog/2008/01/13/backups-con-rsync/
