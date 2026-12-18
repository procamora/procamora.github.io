---
title: Allow specific sudo commands as a normal user
description: How to give a user or group permission to run only a few commands as root with sudo, without opening the door to a root shell
date: 2016-04-20
lastmod: 2026-12-17
slug: permitir-ciertos-comandos-sudo-como-usuario-normal
image: "/covers/linux.png"
tags:
  - sudo
  - hardening
categories:
  - Linux
---

In this post we will see how to let a user run only a few specific commands as root, for example
restarting a service or mounting a drive, without giving them full access with `sudo`. The goal
is to apply least privilege, but a badly written rule can end up giving a root shell, so we will
also see the most common mistakes.

## Where to put the rules

Instead of editing `/etc/sudoers`, we create one file per rule in `/etc/sudoers.d/`, which is
included automatically and is easier to manage with Ansible or to delete afterwards. It is
always edited with `visudo`, since it checks the syntax before saving: a mistake in a sudoers
file can leave us without `sudo` on the whole machine.

```bash
sudo visudo -f /etc/sudoers.d/nginx
```

Files in `/etc/sudoers.d/` whose name contains a `.` or ends in `~` are ignored, so `nginx.conf`
would not work.

## Rule format

```
USERNAME ALL=(root) NOPASSWD: /usr/bin/systemctl restart nginx
```

- **USERNAME**: the user the rule applies to; with a `%` in front it is a group (`%operadores`).
- **ALL**: the machines the rule is valid on; with a single sudoers per machine it is always
  `ALL`.
- **(root)**: the user the command is run as.
- **NOPASSWD:** does not ask for a password; useful for scripts, but without it `sudo` asks for
  one.
- **Command** with an absolute path, which we can get with `command -v systemctl`.

For several commands we separate them with commas. The CD mount example for the `users` group
would look like this:

```
%users ALL=(root) /usr/bin/mount /mnt/cdrom, /usr/bin/umount /mnt/cdrom
```

Once saved, the user can see what they are allowed to do with `sudo -l`.

## Arguments

The arguments we write in the rule are the only ones allowed:

| Rule | What it allows |
|---|---|
| `/usr/bin/systemctl restart nginx` | Only that exact command |
| `/usr/bin/systemctl` | `systemctl` with **any** argument |
| `/usr/bin/systemctl ""` | `systemctl` with no arguments |
| `/usr/bin/systemctl restart *` | `restart` on any service, and more arguments after it |

A command with no arguments or with wildcards usually allows a lot more than we think: with bare
`systemctl` the user can stop any service or enable one of their own, so it is best to always
write the full command.

## Commands that give a root shell

Many programs let you run other commands from inside them, so allowing them with `sudo` is the
same as giving root. Some examples:

- Editors and pagers: `vim`, `nano`, `less`, `more` (`:!sh` in vim, `!sh` in less).
- `find` (`-exec`), `tar` (`--checkpoint-action`), `awk`, `python`, `perl`, `env`.
- Any script the user can modify.

[GTFOBins][gtfobins] lists how to escalate privileges with each binary, and it is the first thing
checked in an audit or a CTF after running `sudo -l`.

To edit a configuration file as root, the editor should not be allowed; instead use `sudoedit`:
the user edits a copy with their own editor and no privileges, and `sudo` copies it to the
destination when saved.

```
USERNAME ALL=(root) sudoedit /etc/nginx/nginx.conf
```

## Checking

```bash
sudo visudo -c
sudo -l -U USERNAME
```

The first validates the syntax of every file, and the second shows, from an account with
permissions, the commands the user is allowed to run.

[gtfobins]: https://gtfobins.github.io/
