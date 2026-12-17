---
title: Privatekey_linux
description: 
date: 2015-12-19
lastmod: 2015-12-19
slug: privatekey_linux
image: "/covers/linux.png"
tags:
  - ssh
  - github
  - privatekey
categories:
  - Linux
---



OpenSSH.GitHub file

`cat ~/.ssh/OpenSSH.GitHub`

```
-----BEGIN RSA PRIVATE KEY-----
Proc-Type: 4,ENCRYPTED
DEK-Info: DES-EDE3-CBC,<IV>

<private key content, base64>
...
-----END RSA PRIVATE KEY-----
```

We create the directory for the keys and put the keys in it with the right permissions

```bash
mkdir -p ~/.ssh
touch ~/.ssh/OpenSSH.GitHub
vim ~/.ssh/OpenSSH.GitHub        # we save the private key content
chmod 600 ~/.ssh/OpenSSH.GitHub  # we remove the unneeded permissions
ssh-add ~/.ssh/OpenSSH.GitHub    # we enter the passphrase and the key is now loaded
```

If we get this error when loading the key with `ssh-add OpenSSH`:

```bash
Could not open a connection to your authentication agent.
```

Then we will have to run `eval $(ssh-agent)` and put it at the end of _.bashrc_ so it runs at the start of every session.



`ssh -T git@github.com`

```
Result
Hi procamora! You've successfully authenticated, but GitHub does not provide shell access.
```

To have the key load automatically at the start of the session, create a script like this one and put it in linux startup; to download it click [here][script]

```bash
#!/usr/bin/expect -f

set USER [exec whoami]

spawn ssh-add /home/$USER/.ssh/OpenSSH
expect "Enter passphrase for /home/$USER/.ssh/OpenSSH:"
send "PASSWORD$\n";
interact
```

Sources: [stackexchange][0]

[0]: http://unix.stackexchange.com/questions/90853/how-can-i-run-ssh-add-automatically-without-password-prompt
[script]: /code/cargaKey.sh
