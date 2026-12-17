---
title: Simplify SSH with the ~/.ssh/config file
description: How to use ~/.ssh/config to connect with aliases, use several keys (for example two GitHub accounts), jump through a bastion and set default options
date: 2015-12-20
lastmod: 2026-12-17
slug: ssh_configfile
image: "/covers/linux.png"
tags:
  - ssh
  - git
categories:
  - Linux
---

In this post we will see how to use the `~/.ssh/config` file so we do not have to type the user,
port, key and address every time we connect over SSH. What we set there is also used by `scp`,
`rsync`, `sftp` and `git`, since they all call the `ssh` client underneath.

## Server alias

Instead of `ssh -p 2222 -i ~/.ssh/id_ed25519 USERNAME@192.168.0.10`, we define a `Host` block:

```
Host servidor
    HostName 192.168.0.10
    User USERNAME
    Port 2222
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

From then on, `ssh servidor` or `scp fichero servidor:/tmp/` is enough.

`IdentitiesOnly yes` makes only the given key be tried. Without this option `ssh` also tries
every key loaded in the agent, so if we have many the server can cut the connection with
`Too many authentication failures` before reaching the right one.

## Several GitHub accounts

GitHub identifies the account by the key, so if we have a personal account and a work one we
cannot use the same key for both. The solution is one alias per account pointing to the same
`HostName`:

```
Host github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_personal
    IdentitiesOnly yes

Host github-trabajo
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_trabajo
    IdentitiesOnly yes
```

Work repositories are cloned with the alias instead of `github.com`:

```bash
git clone git@github-trabajo:ORG/REPO.git
```

For a repository already cloned, it is enough to change the remote:
`git remote set-url origin git@github-trabajo:ORG/REPO.git`.

## Wildcards and a bastion

`Host` accepts wildcards, which is useful to apply the same configuration to a whole network. If
the internal machines are only reachable through a bastion, `ProxyJump` makes the jump
transparently:

```
Host bastion
    HostName 203.0.113.10
    User USERNAME

Host 10.0.*.*
    User root
    ProxyJump bastion
```

With this, `ssh 10.0.1.20` first connects to `bastion` and from there to the internal machine,
without copying any private key to the bastion. For a one-off jump without touching the file
there is `ssh -J bastion root@10.0.1.20`.

## Default options

For each option `ssh` keeps **the first value it finds**, going through the file top to bottom.
For this reason the specific blocks go on top and `Host *` at the end, so its values only apply
when no earlier block has set them:

```
Host *
    ServerAliveInterval 60
    AddKeysToAgent yes
```

- **ServerAliveInterval**: sends a packet every 60 seconds so a NAT or a firewall does not cut
  idle sessions.
- **AddKeysToAgent**: adds the key to the agent the first time it is used, so the key's
  passphrase is only asked for once per session.

If the file grows we can split it with `Include config.d/*` on the **first line**, since
everything after a `Host` belongs to that block.

## Permissions and checking

If other users can write to the file, `ssh` refuses to connect and shows
`Bad owner or permissions on ~/.ssh/config`:

```bash
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

To see the final configuration that will be applied to a host, without actually connecting:

```bash
ssh -G servidor | grep -E '^(hostname|user|port|identityfile|proxyjump) '
```

Every option is in the manual: [ssh_config(5)][man].

[man]: https://man.openbsd.org/ssh_config
