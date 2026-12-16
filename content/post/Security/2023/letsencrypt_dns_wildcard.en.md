---
title: "Let's Encrypt DNS Wildcard"
description: How to get a wildcard TLS certificate for a domain from Let's Encrypt using the DNS challenge.
date: 2023-03-27T08:57:32+02:00
lastmod: 2026-12-16T10:00:00+01:00
slug: "letsencrypt_dns_wildcard"
image: "/covers/security.png"
hidden: false
draft: false
tags:
  - letsencrypt
  - ssl
  - https
  - nginx
  - ecdsa
categories:
  - Security
---


In this post we will see how to get a wildcard TLS certificate for a domain from Let's Encrypt using the DNS challenge.

We use this setup for two reasons:

- DNS challenge: we cannot open the ports certbot needs for the HTTP challenge (80 and 443) on our router.
- Wildcard: a single `*.procamora.com` certificate covers all our services, instead of issuing one per name. Let's Encrypt only issues wildcard certificates through the DNS challenge, so we need to be able to create TXT records in the domain.


## Installation

- Fedora: `sudo dnf install certbot`

- macOS: `brew install certbot`

The rest of the installation and usage instructions are in the [official documentation][certbot_eff].

[certbot_eff]: https://certbot.eff.org/instructions?ws=nginx&os=osx&tab=standard


The commands in this post were run with this version of certbot:

```bash
sudo certbot --version
certbot 2.4.0
```

## Generating the certificate

The command to run is:


```bash
sudo certbot certonly --manual --preferred-challenges=dns --email your_email --server https://acme-v02.api.letsencrypt.org/directory --agree-tos -d '*.procamora.com'
```

To run it without root, add these parameters:

```
--config-dir=./config/ --work-dir=./work/ --logs-dir=./logs/
```


> The domain goes in quotes: without them, zsh tries to expand the `*` as a file pattern and fails with `zsh: no matches found: *.procamora.com`.

The command is interactive and asks a few questions. One of them is to create a TXT record in our domain, to prove that we own it. We create it with the provider we bought the domain from.

```
Please deploy a DNS TXT record under the name:

_acme-challenge.procamora.com.

with the following value:

aRyhYI-l8bP_bGCC2tF20RuWLbepjZzshG8rIu3ABtM
```


![dondominio](/images/2023/letsencrypt_dns_wildcard_dondominio.png)


Once created, the record should propagate within seconds or minutes, depending on our DNS provider. We can check that the TXT record is in place with either of these commands:

```bash
dig -t txt +short _acme-challenge.procamora.com
host -t txt _acme-challenge.procamora.com
```

If everything went well, the certificates are saved in these paths (certbot prints them; they may differ depending on the system):


```
Successfully received certificate.
Certificate is saved at: /etc/letsencrypt/live/procamora.com/fullchain.pem
Key is saved at:         /etc/letsencrypt/live/procamora.com/privkey.pem
This certificate expires on 2023-06-25.
These files will be updated when the certificate renews.
```

Certbot also warns us that this certificate **will not renew by itself**:


```
NEXT STEPS:
- This certificate will not be renewed automatically. Autorenewal of --manual certificates requires the use of an authentication hook script (--manual-auth-hook) but one was not provided. To renew this certificate, repeat this same certbot command before the certificate's expiry date.
```


## Renewal

With `--manual`, `certbot renew` cannot renew the certificate: it does not know how to create the TXT record. There are two options:

- **Renew it by hand**: run the same command again before the certificate expires (90 days) and create the TXT record again.
- **Automate it**: let certbot create the TXT record through our DNS provider's API. Use a DNS plugin if there is one for our provider (for example, `certbot-dns-cloudflare` or `certbot-dns-route53`), or a script of our own in `--manual-auth-hook` (plus `--manual-cleanup-hook` to remove the record afterwards). Certbot stores the plugin or the hooks in the renewal configuration, so issuing the certificate this way once is enough.

Once renewal is automated, we can schedule `certbot renew` in a cron job:

```bash
echo "0 12 */15 * *   root    certbot renew -q" | sudo tee -a /etc/cron.d/letsencrypt
```

> `certbot renew` only renews certificates with less than 30 days left, so it is safe to run it often. I run it every 15 days because this server is not always on; if yours is, twice a day is better, as the official documentation recommends:

```bash
echo "0 0,12 * * * root $(command -v python3) -c 'import random; import time; time.sleep(random.random() * 3600)' && sudo $(command -v certbot) renew -q" | sudo tee -a /etc/crontab > /dev/null
```


## Nginx Proxy Manager


The last step is to use the certificate. I use Nginx Proxy Manager because it makes managing hosts and ACLs easy.

![nginx](/images/2023/letsencrypt_dns_wildcard_nginx.png)
