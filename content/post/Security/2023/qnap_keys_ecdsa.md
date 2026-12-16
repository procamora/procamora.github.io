---
title: "Qnap con certificado ECDSA"
description: Actualmente, Let's Encrypt genera los certificados usando el algoritmo ECDSA (Elliptic Curve Digital Signature Algorithm), en vez de usar RSA (Rivest, Shamir y Adleman).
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


## Introducción


Actualmente, Let's Encrypt genera los certificados usando el algoritmo ECDSA (Elliptic Curve Digital Signature Algorithm), en vez de usar RSA (Rivest, Shamir y Adleman).

Esto genera un problema, ya que la interfaz web de QNAP no soporta ECDSA ni RSA con una clave superior a 2048 bits. Sin embargo, el servidor web sí que tiene la capacidad de utilizarlos.

> Pruebas realizadas en la versión de firmware: QTS 5.0.1.2346


## Ansible

Para poder usar nuestro certificado generado por Let's Encrypt, tendremos que cargarlo a mano. Lo automatizaremos con Ansible.


Fichero `inventory`:

```
[all:vars]
ansible_ssh_private_key_file=~/.ssh/id_ed25519

[test]
nas.example.com
```

Fichero `main.yml`:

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

Antes de la primera ejecución, conéctate una vez por SSH al NAS y comprueba la huella de la clave del host, para que quede en `known_hosts`. No desactives la comprobación con `StrictHostKeyChecking=no`: sin ella, nada te avisa si alguien suplanta al NAS y le acabas entregando la clave privada del certificado.

Podemos ejecutar el playbook con el siguiente comando (`-K` pide la contraseña para escalar a `admin`):

```bash
ansible-playbook -i inventory main.yml -v -K
```

Los valores que probablemente tengas que cambiar son:

 - `ansible_user: procamora`. Nuestro usuario del QNAP.
 - `ansible_python_interpreter: /share/CACHEDEV1_DATA/.qpkg/Python3/python3/bin/python3`. Ruta del binario de python3 que necesita ansible.
 - `MY_HOME: "{{ lookup('env', 'HOME') }}/procamora.com/letsencrypt/live/procamora.com"`. Ruta donde letsencrypt ha generado el certificado.
 - `ansible_ssh_private_key_file=~/.ssh/id_ed25519`. Ruta de nuestra clave privada para conectarnos por SSH.
 - `nas.example.com`. Nombre o IP de nuestro NAS.


## Verificación


Una vez ejecutado el playbook, podemos acceder con el navegador y verificar:

 - El navegador considera que el certificado es válido.
 - QNAP reconoce nuestro certificado wildcard como válido.


![qnap_ecdsa](/images/2023/qnap_ecdsa.png)



Fuentes: [hilo del foro de QNAP][fuente0]

[fuente0]: https://forum.qnap.com/viewtopic.php?t=110557
