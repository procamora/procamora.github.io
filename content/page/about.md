---
title: Acerca de
description: Arquitecto de ciberseguridad. Aquí escribo sobre mi homelab, DevSecOps y seguridad de infraestructura.
aliases:
  - about
  - about-es
  - contact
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

Soy Pablo, **Cyber Security Architect** especializado en seguridad de infraestructura.

Desde 2020 me dedico a proteger plataformas cloud y on-premise, principalmente AWS y OpenStack.
Empecé como ingeniero: hardening de Red Hat según los CIS Benchmarks, gestión de
vulnerabilidades y automatización de la seguridad con Terraform, Ansible, Python y Jenkins.
Desde 2022 diseño arquitecturas de seguridad y mido con datos el cumplimiento de los controles
y el estado de las vulnerabilidades.

## Qué vas a encontrar aquí

Este blog es mi cuaderno de laboratorio. En casa tengo un **homelab que trato como si fuera
producción**, y aquí cuento lo que monto, lo que se rompe y cómo lo arreglo, con la
configuración real (sin datos sensibles).

Lo construyo con mentalidad DevSecOps: secretos en Vault, *least privilege*, mínima superficie
expuesta a Internet y cada concesión de seguridad decidida y documentada.

Si quieres empezar por algún sitio, mira la categoría [Homelab](/categories/homelab/). También
quedan entradas más antiguas de Linux, pentesting y Hack The Box.

## El homelab en resumen

<!-- TODO: rack photo (EXIF removed, no visible labels, IPs or serial numbers) -->

- **Virtualización**: clúster de Proxmox VE con contenedores LXC, máquinas KVM y SDN.
- **Plataforma**: Consul, Vault y Nomad, con unos 70 servicios desplegados como jobs.
- **Datos**: MariaDB Galera y PostgreSQL con Patroni en alta disponibilidad, y GlusterFS como
  almacenamiento compartido.
- **Acceso**: nada de puertos abiertos; lo publicado va por Cloudflare Tunnel y Access, con SSO
  en Authentik y MFA. VPN *site-to-site* con NetBird.
- **Observabilidad y seguridad**: Prometheus y Alertmanager, Wazuh como SIEM y avisos de
  vulnerabilidades nuevas en lo que tengo desplegado.
- **Todo como código**: OpenTofu con Terragrunt, Ansible y CI en GitHub Actions.

## Por qué *fireroot*

El *firewall* y *root*: lo primero que un atacante intenta saltarse y lo último que quiere
conseguir. Aquí escribo sobre todo lo que hay en medio.

## Fuera de la pantalla

De pequeño desmontaba todo para entender cómo funcionaba. Entonces no siempre conseguía
volver a montarlo; ahora casi siempre. Sigo igual, solo que ahora con herramientas: si algo me
interesa, aprendo a hacerlo yo. Si algo me define es la cultura *DIY* (*Do it yourself*).

- Diseño PCB y sueldo mis propios circuitos.
- Fabrico mis muebles y he construido mi barbacoa.
- Obra en casa: la solera de hormigón y el enlucido de paredes también son míos.
- Cuido un huerto y, cuando puedo, me voy a escalar.

## Contacto

- Correo: [contact@procamora.com](mailto:contact@procamora.com)
- [GitHub](https://github.com/procamora) y [LinkedIn](https://es.linkedin.com/in/pablo-rocamora)
- Los comentarios de cada artículo están abiertos (con tu cuenta de GitHub) para dudas o
  correcciones.
