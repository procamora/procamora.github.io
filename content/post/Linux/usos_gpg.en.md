---
title: Using gpg
description: Basic GnuPG commands to create keys, exchange them, and encrypt, sign and decrypt files.
date: 2015-11-28
lastmod: 2026-12-17
slug: usos_gpg
image: "/covers/linux.png"
tags:
  - gpg
categories:
  - Linux
---


Basic GnuPG (`gpg`) commands to create a key pair, exchange keys with other people, and encrypt, sign and decrypt files.

> This article is from 2015 and I revised it in 2026. Every command runs **without `sudo`**: each user has their own keyring in `~/.gnupg`, and with `sudo` you would be using root's.


## Create a key pair

Generate your key pair (public and private):

```bash
gpg --full-generate-key
```

Current GnuPG versions default to elliptic-curve keys (ed25519/cv25519), which are a good choice. It asks for a name, an email, an expiry date and a passphrase to protect the private key.

When it creates the key, GnuPG also writes a revocation certificate to `~/.gnupg/openpgp-revocs.d/`. Keep it somewhere else: it lets you invalidate the key if you lose it or it gets stolen.


## Export and import keys

Export your public key as text (`--armor`) to give it to whoever will encrypt files for you:

```bash
gpg --armor --export UID > public-key.asc
```

`UID` can be the email, the name or the key ID.

To import someone else's public key:

```bash
gpg --import public-key.asc
```

Before trusting an imported key, check its fingerprint with its owner over another channel (in person, by phone…):

```bash
gpg --fingerprint UID
```

If it matches, sign it to record that you have verified it:

```bash
gpg --sign-key UID
```

To back up your private key:

```bash
gpg --armor --export-secret-keys UID > private-key.asc
```

That file is your private key: keep it encrypted and off the machine, never next to the data it protects.


## Encrypt and decrypt

To sign (`--sign`) and encrypt (`--encrypt`) a file for a recipient (`-r`), with text output (`--armor`):

```bash
gpg --sign --encrypt --armor -r UID test.txt
```

This creates `test.txt.asc`. It asks for your private key's passphrase, which is needed to sign.

To decrypt it:

```bash
gpg --output output.txt --decrypt test.txt.asc
```

You can decrypt any file encrypted with your public key, whichever machine it comes from: all you need is your private key.

If you only want to protect a file with a password, without keys, use symmetric encryption:

```bash
gpg --symmetric test.txt
```


## Key management

List the public and private keys in your keyring:

```bash
gpg --list-keys
gpg --list-secret-keys
```

Delete a key from the keyring (if it is yours, delete the private key first):

```bash
gpg --delete-secret-keys 'test@test.com'
gpg --delete-keys 'test@test.com'
```
