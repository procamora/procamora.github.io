---
title: Managing users and groups
description: Create, modify and delete users and groups on Linux, using an FTP-only user as an example.
date: 2015-11-01
lastmod: 2026-12-17
slug: users-and-groups
image: "/covers/linux.png"
tags:
  - ftp
categories:
  - Linux
---


As an example, we create a user that only accesses the server over FTP and cannot log in to a shell.

### Create the user

```bash
sudo useradd -m -G ftp -d /home/ftp/rocky -s /sbin/nologin -c "Full Name" rocky
```

```
-m                 Creates the home directory
-G ftp             The user belongs to the ftp group
-d /home/ftp/rocky The user's home directory
-s /sbin/nologin   The user's shell; nologin prevents shell logins
-c "Full Name"     Comment (full name)
```

> Some FTP servers only accept users whose shell is listed in `/etc/shells`. If yours does, add `/sbin/nologin` to that file instead of giving the user a real shell.

### Set a password

```bash
sudo passwd rocky
```


### Modify a user

```bash
sudo usermod -s /bin/bash rocky
```

```
-c  Adds or changes the comment in /etc/passwd
-d  Changes the user's home directory (with -m, also moves its contents)
-g  Changes the user's primary group (GID)
-G  Sets the supplementary groups, comma-separated
-a  With -G, appends the groups instead of replacing them
-l  Changes the user's login name
-L  Locks the user's account
-s  Changes the user's shell
-u  Changes the user's UID
-U  Unlocks an account locked with -L
```

> **Careful with `-G`:** without `-a`, it leaves the user in **only** the groups given and removes the rest. To add a group: `sudo usermod -aG group user`.


### Delete a user

```bash
sudo userdel user_name       # removes it from /etc/passwd and /etc/shadow
sudo userdel -r user_name    # also removes its home directory and mail spool
sudo userdel -f user_name    # removes it even if it is logged in
```


### Groups

```bash
sudo groupadd group_name               # create a group
sudo gpasswd -a user group_name        # add a user to the group
sudo gpasswd -d user group_name        # remove them from the group
groups user                            # show a user's groups
```
