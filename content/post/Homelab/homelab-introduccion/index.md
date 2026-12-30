---
title: "Homelab. Introducción y objetivos"
description: "Cómo una smarthome acabó siendo mi laboratorio para diseñar, romper y recuperar infraestructura"
date: 2026-12-17T10:00:00+01:00
lastmod: 2026-12-18T10:00:00+01:00
slug: "homelab-introduccion"
image: /covers/homelab.png
draft: false
categories: [Homelab]
tags: [homelab, proxmox, nomad, vault, consul, devsecops]
series: [Homelab]
seriesWeight: 10
---

Mi homelab empezó con la idea de tener domótica en casa. Pronto quise poder reiniciar o actualizar un servicio sin llevarme por delante a los demás (y sin que mi mujer me matara), así que separé las bases de datos, repartí la carga entre varios equipos y empecé a diseñar contando con que las cosas fallan (y me han fallado mucho).

Por el camino descubrí que tenía en casa el sitio perfecto para practicar lo que uso en mi trabajo (infrastructure security en un banco) y para probar lo que quería aprender. Hoy, como la domótica de casa ya funciona bien, su objetivo principal ha cambiado: ahora es aprender a diseñar, operar, romper y recuperar una infraestructura de principio a fin.

Escribo esta serie como una bitácora: qué decidí, por qué y qué falló. No es una guía para copiar y pegar, pero si te sirve para montar algo parecido o te ahorra algún tropiezo, el tiempo que le he dedicado habrá merecido la pena.

Las direcciones IP y los datos sensibles que aparecen en la serie son de ejemplo (un agente hace un segundo check para que no publique nada que no deba), pero el diseño es el real.

## Cómo he llegado hasta aquí

Empecé con una Raspberry Pi, luego tuve dos, más adelante me compré un Intel NUC, después añadí otro mini PC y, al final, no dejaba de comprar hardware.

En software pasé de Raspbian a Fedora Server, con los servicios en Docker Compose. Más tarde migré a Proxmox, con un LXC por servicio y Docker dentro de cada uno. Finalmente di el salto a Nomad: los LXC son ahora los clientes de Nomad, que decide dónde se despliega cada servicio. Eso sí, me obligó a montar un file system en red con GlusterFS.

## Objetivos

Voy a partir de la premisa de que la infraestructura core, las bases de datos y la domótica (smarthome) pertenecen a producción, porque si fallan se nota en casa rápidamente. El resto es desarrollo y puedo romperlo y arreglarlo con calma.

- **Aprender**: practicar lo que uso en el trabajo y probar tecnologías nuevas, desde la instalación hasta la recuperación. No es lo mismo usar Vault que montarlo desde cero.
- **Resiliencia**: alta disponibilidad donde tenga sentido y backups que se puedan restaurar (verificados).
- **Seguridad por ambos lados**: aplicar hardening, comprobar atacando que de verdad funciona y aprender a generar las métricas y alertas que delatan el ataque.
- **Servicios para casa**: smarthome, cámaras de seguridad, fotos, música, tareas, notas, etc.

Es la misma idea que la serie [Escenario para Pentesting](/p/escenario_para_pentesting_i_introduccion/), con Red Team y Blue Team sobre los mismos servicios, pero con servicios que se usan a diario en lugar de un laboratorio desechable con datos sintéticos. Así trabajo con datos reales y entiendo lo difícil que es aplicar hardening sin interrumpir nada y sin que mi familia deje de usarlo.

## Principios de diseño

- **Principle of least privilege**: cada servicio tiene solo los permisos mínimos que necesita. Los secrets únicamente están en Vault.
- **Attack surface**: exponer lo mínimo posible. Las webs se publican por Cloudflare Tunnel, con Cloudflare Access como capa previa de autenticación, y el resto se accede por VPN si estoy fuera de casa.
- **IaC**: OpenTofu crea la infraestructura y los servicios, Ansible configura los hosts y Nomad despliega los contenedores. Lo que no se puede volver a desplegar desde el repositorio no está terminado.
- **Circular Dependency**: Consul, Vault, Nomad, el DNS interno y el reverse proxy tienen al menos una instancia fuera de Nomad, para poder levantarlo todo tras un arranque en frío.
- **Risk acceptance**: lo que dejo sin hacer queda documentado como deuda técnica o riesgo asumido.
- **Postmortems**: de cada incidente importante escribo qué pasó, la causa y qué cambié.

## Herramientas principales

- [**Proxmox VE**][proxmox]: hypervisor de todo el clúster, con LXC, KVM, SDN y firewall.
- [**OpenTofu**][opentofu]: IaC para Proxmox, Cloudflare, Vault, NetBird y MikroTik, entre otros.
- [**Ansible**][ansible]: configuración de todos los hosts: nodos de Proxmox, LXC, VM, NAS y Raspberry Pi.
- [**Consul**][consul]: service discovery y health checks. Sus tags generan las rutas en Traefik.
- [**Vault**][vault]: secrets, cifrado del tfstate, SSH CA y PKI.
- [**Nomad**][nomad]: orquestador de contenedores, integrado con Consul y Vault. Más sencillo y ligero que Kubernetes.
- [**Traefik**][traefik]: reverse proxy y certificados TLS.
- [**Authentik**][authentik]: identity provider, con SSO por OIDC y SAML.
- [**NetBird**][netbird]: ZTNA/VPN para acceder desde fuera y unir otras redes al clúster.
- [**Wazuh**][wazuh]: SIEM, para detectar y analizar lo que pasa en los hosts y servicios.
- **Observability**: [Prometheus][prometheus] para métricas y alertas, y [Grafana][grafana] para dashboards.

Por qué se eligió cada una frente a sus alternativas lo veremos en el siguiente artículo.

[proxmox]: https://www.proxmox.com/en/products/proxmox-virtual-environment/overview
[opentofu]: https://opentofu.org/
[ansible]: https://www.ansible.com/
[consul]: https://developer.hashicorp.com/consul
[vault]: https://developer.hashicorp.com/vault
[nomad]: https://developer.hashicorp.com/nomad
[traefik]: https://traefik.io/traefik/
[authentik]: https://goauthentik.io/
[netbird]: https://netbird.io/
[wazuh]: https://wazuh.com/
[prometheus]: https://prometheus.io/
[grafana]: https://grafana.com/

## Hardware

![Rack del homelab: mini PC y placas en las bandejas, dos NAS encima y dos SAI al lado](/img/homelab-rack.jpg)

Mini PC y equipos de sobremesa pequeños de distintas generaciones:

| Nodo | CPU | Núcleos | RAM | SSD | Consumo en reposo |
|---|---|---|---|---|---|
| pve00 | Intel Pentium Silver N6005 | 4 | 16 GB | 500 GB | ~8 W |
| pve01 | Intel Core i7-10710U (NUC) | 6 | 32 GB | 500 GB | ~10 W |
| pve02 | Intel Core i5-8500 | 6 | 32 GB | 500 GB | ~18 W |
| pve03 | Intel N100 | 4 | 16 GB | 1 TB | ~10 W |
| pve04 | Intel Core i5-6500 | 4 | 32 GB | 500 GB | ~13 W |
| pve05 | Intel Core i5-8500T | 6 | 32 GB | 500 GB | ~12 W |

En total son 30 núcleos y 160 GB de RAM.

| Bloque | Consumo medio |
|---|---|
| Mini PC, PBS y SAI | ~215 W |
| NAS | ~35 W |
| Red (router y switches) | ~25 W |
| Raspberry Pi 4 | ~4 W |
| **Total** | **~280 W** |

Con la luz a 0,15 €/kWh son unos **31 €** al mes. Es uno de los motivos por los que uso mini PC y equipos pequeños en lugar de servidores de rack.

Además de los nodos:

- **2 NAS**: uno siempre encendido, con servidores de Consul, Vault y Nomad y el NFS de Proxmox. El otro solo se enciende un par de horas al día, a modo de backup frío: se añaden ficheros nuevos, pero no se borra nada.
- **Raspberry Pi 4**: servidores de Consul, Vault y Nomad, y qdevice de Proxmox.
- **Proxmox Backup Server** en una máquina aparte.
- **Red**: un router MikroTik y cuatro switches, uno central de 2,5 Gbit/s y tres de 1 Gbit/s.
- **2 SAI**, que se reparten el clúster, el router y los NAS.
- **Coral TPU** para la detección de objetos en Frigate.

Tener nodos tan distintos obliga a que ningún servicio dependa de una máquina concreta, y a cambio me permite jugar con el balanceo de nodos, los jobs de Nomad, HA, etc.

## Arquitectura

![Arquitectura del homelab: Cloudflare y MikroTik delante del clúster Proxmox, tiers de Nomad, NAS, PBS y Raspberry Pi](arquitectura.svg)

Los **tiers** agrupan los servicios según su propósito. El tier0 queda fuera de Nomad y del tier1
al tier5 cada uno es un grupo de clientes de Nomad, lo que decide dónde corre cada servicio, acota los
permisos (un job del tier3 no puede leer los secrets de las databases del tier2) y permite saber qué
se ve afectado cuando cae un grupo.

Fuera de casa, NetBird enlaza además otra vivienda y dos clientes de Nomad en la nube, en proveedores
distintos, uno en Europa y otro en EE. UU. Así, si el fin de semana hay partido y las operadoras
bloquean rangos de IP de Cloudflare (por petición de cierto señor), puedo salir por EE. UU.

## IA en el homelab

Cuando empecé a usar IA, el 80 % de la infraestructura ya estaba montada. Desde entonces me está permitiendo profundizar mucho más en cada servicio. Por ejemplo, al revisar las métricas de Prometheus descubrí errores que no estaba contemplando y formas de usar esas métricas que no conocía. También me ayudó a detectar un problema de hardware en uno de los nodos: por una mala refrigeración, la CPU y el SSD se calentaban tanto que perdían rendimiento.

### Metodología

1. Planteo un objetivo y acordamos un plan de trabajo.
2. El agente trabaja en su propio worktree y levanta infraestructura virtual para probar.
3. Cuando tiene una PoC válida, abre un PR a `dev`.
4. Reviso todos los cambios y propongo mejoras hasta que queda como quiero.
5. Acepto el PR y el agente despliega desde `dev`, analizando el deploy completo. Si detecta algo que no debería, abre otro PR.

El ciclo se repite hasta tener una PoC completamente funcional. Si algo sale mal, despliego `main` desde Semaphore y recupero la configuración anterior.

### Agentes

| Agente | Para qué | Edita |
|---|---|---|
| `architect` | Diseño, riesgos, alternativas y plan de tareas | No |
| `security-engineer` | IAM, secrets, TLS/PKI, hardening y red | No |
| `platform-engineer` | Consul, Nomad y Vault | Sí |
| `devops` | Ansible, OpenTofu, Linux, Docker y CI/CD | Sí |
| `developer` | Scripts, código y tests | Sí |
| `reviewer` | Revisión independiente | No |
| `command-checker` | Segundo check de comandos peligrosos | No |

### Permisos

Los agentes tienen tokens propios, en general de solo lectura. Cuando hay que escribir, se hace con Terragrunt, cuyos tokens sí tienen permisos de escritura.

## Estructura de la serie

Iré de las capas más bajas a las más altas. En cada artículo cuento el problema, el diseño, qué falló y qué haría distinto; en los temas con más miga habrá además una versión **a fondo**.

Estos son los principales bloques:

1. **Infrastructure**: Proxmox, NAS, MikroTik, red del clúster, IaC y GlusterFS.
2. **tier0**: Circular Dependency, DNS, Consul, Vault, Nomad, ACL y Authentik.
3. **tier1, ingress**: Traefik, Cloudflare Tunnel, NetBird, registry y correo del dominio.
4. **tier2, databases**: MariaDB Galera, PostgreSQL con Patroni, Redis, HAProxy e InfluxDB.
5. **tier3, smarthome**: Home Assistant, MQTT, Zigbee2MQTT, ESPHome y Node-RED.
6. **tier4, security & media**: Wazuh, Frigate, Immich, Calibre-Web y Navidrome.
7. **tier5, daily services**: Vikunja, Joplin y otros servicios pequeños.
8. **Automation**: OpenTofu con Terragrunt, Semaphore, CI y avisos de vulnerabilidades.
9. **Observability & backups**: Prometheus, Alertmanager, Grafana, SAI y backups.
10. **Cierre**: lo que haría distinto y lo que viene.

Cualquier duda, corrección o alternativa, en los comentarios.
