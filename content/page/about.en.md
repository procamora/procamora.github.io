---
title: About
description: Cybersecurity architect. I write about my homelab, DevSecOps and infrastructure security.
aliases:
  - about
  - about-en
  - contact-en
license: CC BY-NC-ND
lastmod: '2026-12-16'
hideMeta: true
menu:
  main:
    weight: -60
    params:
      icon: user
comments: false
---

I'm Pablo, a **Cyber Security Architect** focused on infrastructure security.

Since 2020 I have been securing cloud and on-premise platforms, mainly AWS and OpenStack. I
started as an engineer: Red Hat hardening based on the CIS Benchmarks, vulnerability management
and security automation with Terraform, Ansible, Python and Jenkins. Since 2022 I design
security architectures and use data to measure control compliance and the state of
vulnerabilities.

## What you will find here

This blog is my lab notebook. At home I run a **homelab that I treat as if it were
production**, and here I write about what I build, what breaks and how I fix it, with the real
configuration (without sensitive data).

I build it with a DevSecOps mindset: secrets in Vault, least privilege, minimal attack surface
exposed to the Internet, and every security trade-off decided and documented.

If you want a place to start, see the [Homelab](/en/categories/homelab/) category. There are
also older posts about Linux, pentesting and Hack The Box.

## The homelab in short

![Homelab rack: mini PCs and boards on the shelves, two NAS on top and two UPSs beside it](/img/homelab-rack.jpg)

- **Virtualisation**: Proxmox VE cluster with LXC containers, KVM machines and SDN.
- **Platform**: Consul, Vault and Nomad, with around 70 services deployed as jobs.
- **Data**: highly available MariaDB Galera and PostgreSQL with Patroni, and GlusterFS as
  shared storage.
- **Access**: no open ports; whatever is published goes through Cloudflare Tunnel and Access,
  with SSO in Authentik and MFA. Site-to-site VPN with NetBird.
- **Observability and security**: Prometheus and Alertmanager, Wazuh as SIEM and alerts about
  new vulnerabilities in what I run.
- **Everything as code**: OpenTofu with Terragrunt, Ansible and CI on GitHub Actions.

## Why *fireroot*

The *firewall* and *root*: the first thing an attacker tries to get past and the last thing
they want to get. Here I write about everything in between.

## Away from the screen

As a child I took everything apart to understand how it worked, although I could not always
put it back together. Not much has changed; the difference is that now it almost always works
again.

I find it hard to pay for something I can learn to do myself. That is how I ended up designing
my own PCBs, making my furniture, building my barbecue, pouring a concrete slab and plastering
walls. And when I really want to switch off, I go to my vegetable garden or climbing.

All of that is closer to my job than it looks. The slab is what nobody sees and what holds
everything up, like the network or the storage of a cluster: get it wrong and you pay for it
for years. *Measure twice, cut once* is the best change policy I know. And climbing teaches you
to check your knot and harness before you go up, which is pretty much checking the backup before an
upgrade.

## Contact

- Email: [contact@procamora.com](mailto:contact@procamora.com)
- [GitHub](https://github.com/procamora) and [LinkedIn](https://es.linkedin.com/in/pablo-rocamora)
- Comments on every post are open (with your GitHub account) for questions or corrections.

## Disclaimer

Everything I write here is personal: my own opinions and experiments, not those of my employer
or any client. Code and configuration are shared as is: they work in my homelab, but review
them before taking them to production. And if it is Friday afternoon, better wait until
Monday.
