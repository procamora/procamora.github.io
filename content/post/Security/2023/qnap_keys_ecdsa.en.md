---
title: "QNAP with an ECDSA certificate"
description: Let's Encrypt now issues certificates with ECDSA (Elliptic Curve Digital Signature Algorithm) keys instead of RSA (Rivest, Shamir and Adleman).
date: 2023-04-06T17:23:26+02:00
lastmod: 2026-12-16T10:00:00+01:00
slug: "qnap_keys_ecdsa"
image: /covers/security.png
hidden: false
draft: false
tags:
  - letsencrypt
  - ssl
  - https
  - qnap
  - ansible
  - ecdsa
categories:
  - Security
---


## Introduction


Let's Encrypt now issues certificates with ECDSA (Elliptic Curve Digital Signature Algorithm) keys instead of RSA (Rivest, Shamir and Adleman).

This is a problem, because the QNAP web interface supports neither ECDSA keys nor RSA keys longer than 2048 bits. The web server itself, however, can use them.

> Tested on firmware version QTS 5.0.1.2346


## Ansible

To use our Let's Encrypt certificate, we have to upload it by hand. We will automate that with Ansible.

`inventory` file:

```
[all:vars]
ansible_ssh_private_key_file=~/.ssh/id_ed25519

[test]
nas.example.com
```

`main.yml` file:

```yaml
---
# ansible-playbook -i inventory main.yml -v -K
- name: Playbook QNAP SSL
  hosts: all
  become: false
  become_method: sudo
  become_user: admin
  gather_facts: false
  vars:
    ansible_user: procamora
    ansible_python_interpreter: /share/CACHEDEV1_DATA/.qpkg/Python3/python3/bin/python3

  pre_tasks:
    - name: set custom home
      ansible.builtin.set_fact:
        MY_HOME: "{{ lookup('env', 'HOME') }}/procamora.com/letsencrypt/live/procamora.com"

  tasks:
    # 1) SSH into your NAS and go to /etc/stunnel/
    # 2) replace the backup.cert with your own certificate (PEM format, no human readable content)
    # 3) replace backup.key with your own private key (PEM format, no human readable content)
    # 5) replace uca.pem with your certificate chain (PEM format, no human readable content)
    - name: Copy files
      ansible.builtin.copy:
        src: "{{ MY_HOME }}/{{ item.src }}"
        dest: "/etc/stunnel/{{ item.dest }}"
        mode: 0600
        owner: admin
        group: administrators
        backup: true
      become: true
      loop:
        - { src: cert.pem, dest: backup.cert }
        - { src: privkey.pem, dest: backup.key }
        - { src: chain.pem, dest: uca.pem }

    # 4) replace stunnel.pem with your private key+certificate (PEM format, no human readable content)
    - name: create stunnel.pem (key+certificate)
      ansible.builtin.copy:
        content: "{{ lookup('file', MY_HOME ~ '/privkey.pem') }}\n{{ lookup('file', MY_HOME ~ '/cert.pem') }}"
        dest: /etc/stunnel/stunnel.pem
        mode: 0600
        owner: admin
        group: administrators
        backup: true
      become: true

    # 6) execute /etc/init.d/thttpd.sh restart
    # 7) execute /etc/init.d/stunnel.sh restart
    # 8) execute /etc/init.d/Qthttpd.sh restart
    - name: restart services
      ansible.builtin.shell: "/etc/init.d/{{ item }} restart"
      become: true
      loop:
        - thttpd.sh
        - stunnel.sh
        - Qthttpd.sh
```

Before the first run, SSH into the NAS once and check the host key fingerprint, so that it ends up in `known_hosts`. Do not turn the check off with `StrictHostKeyChecking=no`: without it, nothing warns you if someone impersonates the NAS, and you would end up handing them the certificate's private key.

Run the playbook with the following command (`-K` prompts for the password used to become `admin`):

```bash
ansible-playbook -i inventory main.yml -v -K
```

Values you will probably need to change:

 - `ansible_user: procamora`. Our QNAP user.
 - `ansible_python_interpreter: /share/CACHEDEV1_DATA/.qpkg/Python3/python3/bin/python3`. Path to the python3 binary Ansible needs.
 - `MY_HOME: "{{ lookup('env', 'HOME') }}/procamora.com/letsencrypt/live/procamora.com"`. Path where Let's Encrypt saved the certificate.
 - `ansible_ssh_private_key_file=~/.ssh/id_ed25519`. Path to our private key for SSH.
 - `nas.example.com`. Name or IP of our NAS.


## Verification


Once the playbook has run, open the NAS in the browser and check that:

 - The browser accepts the certificate as valid.
 - QNAP recognises our wildcard certificate as valid.


![qnap_ecdsa](/images/2023/qnap_ecdsa.png)



Sources: [QNAP forum thread][fuente0]

[fuente0]: https://forum.qnap.com/viewtopic.php?t=110557
