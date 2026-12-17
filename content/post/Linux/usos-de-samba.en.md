---
title: Sharing and mounting folders with Samba
description: How to share a folder with Samba on Linux and mount it from another machine, either quickly for testing or permanently with a credentials file
date: 2016-04-22
lastmod: 2026-12-17
slug: usos-de-samba
aliases:
  - /p/carpetas-compartidas-samba/
image: "/covers/linux.png"
tags:
  - samba
  - cifs
  - fstab
categories:
  - Linux
---

In this post we will see how to share a folder with [Samba][samba] on a Linux server and how to
mount it from another Linux machine, both quickly for testing and permanently.

In the examples the server is `192.168.0.10`, the shared folder is called `datos` and the
credentials are `USERNAME` and `PASSWORD`, which should be replaced with our own.

## Server

We install Samba:

- Debian/Ubuntu: `sudo apt install samba`
- Fedora: `sudo dnf install samba`

### User

Samba has its own password database, but every Samba user also has to exist on the system. If we
are only going to use it to access the shared folders, we create it with no home directory and no
shell, so it cannot log into the server:

```bash
sudo useradd -M -s /usr/sbin/nologin USERNAME
```

We set its Samba password and enable it:

```bash
sudo smbpasswd -a USERNAME
sudo smbpasswd -e USERNAME
```

To list the Samba users with all their details:

```bash
sudo pdbedit -L -v
```

### Shared folder

We create the folder and assign it to the user:

```bash
sudo mkdir -p /srv/samba/datos
sudo chown USERNAME: /srv/samba/datos
```

We add the folder at the end of `/etc/samba/smb.conf`:

```ini
[datos]
   path = /srv/samba/datos
   valid users = USERNAME
   read only = no
   browseable = yes
```

We check that the configuration has no errors with `testparm`, which also shows the effective
configuration:

```bash
testparm /etc/samba/smb.conf
```

And we restart the service, which is called `smbd` on Debian/Ubuntu and `smb` on Fedora:

```bash
sudo systemctl enable --now smbd    # Debian/Ubuntu
sudo systemctl enable --now smb     # Fedora
```

On Fedora we also need to open the firewall and label the folder for SELinux, since otherwise
Samba will not be able to read it even if the permissions are correct:

```bash
sudo firewall-cmd --permanent --add-service=samba
sudo firewall-cmd --reload
sudo semanage fcontext -a -t samba_share_t "/srv/samba(/.*)?"
sudo restorecon -Rv /srv/samba
```

## Client

On the machine that is going to mount the folder we need the `cifs-utils` package (`sudo apt
install cifs-utils` or `sudo dnf install cifs-utils`) and a mount point:

```bash
sudo mkdir -p /mnt/datos
```

### Quick mount for testing

The simplest way is to pass the username and password in the command itself:

```bash
sudo mount -t cifs //192.168.0.10/datos /mnt/datos -o username=USERNAME,password=PASSWORD,vers=3.0
```

> For testing only: the password stays in the shell history, and any user on the machine can see
> it with `ps` while the command is running.

### Permanent mount with a credentials file

To mount it permanently, we save the credentials in a file only root can read:

```bash
sudo tee /root/.smbcredentials >/dev/null <<'EOF'
username=USERNAME
password=PASSWORD
EOF
sudo chmod 600 /root/.smbcredentials
```

And we add the line to `/etc/fstab`, giving the local user and group that will own the mounted
files (`id -u` and `id -g` give us our own):

```
//192.168.0.10/datos  /mnt/datos  cifs  credentials=/root/.smbcredentials,uid=1000,gid=1000,vers=3.0,_netdev,nofail  0  0
```

- `_netdev`: waits for the network to be available before mounting.
- `nofail`: if the server does not respond, the machine still boots.
- `vers=3.0`: forces SMB 3, since SMB 1 is insecure and is disabled in current versions of Samba
  and Windows.

Finally, we mount everything in `fstab` to check the line is correct:

```bash
sudo mount -a
df -h /mnt/datos
```

Source: [Ubuntu Wiki][ubuntu_wiki]

[samba]: https://www.samba.org/
[ubuntu_wiki]: https://web.archive.org/web/20260904091815/https://wiki.ubuntu.com/MountWindowsSharesPermanently
