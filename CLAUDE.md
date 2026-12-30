# CLAUDE.md

Web personal en Hugo + Stack v4 (módulo de Hugo). Cómo está montada, ramas y comprobaciones:
[README.md](README.md). Este fichero son las reglas para escribir y mantener artículos.

## Repositorio público: seguridad primero

- **Nada del homelab real**: ni IPs internas, ni nombres de máquinas (`*.node.consul`, hosts <!-- gitleaks:allow (describes the rule) -->
  concretos), ni nombres DDNS de casa, rutas `kv/...` de Vault, tokens, IDs de cuentas/túneles/zonas de Cloudflare o NetBird,
  correos, IP pública de casa ni capturas con esos datos (revisar también las imágenes).
- Ejemplos: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` (RFC 5737), `example.com`,
  `nas01`, `node1`… El diseño sí se cuenta (tiers, VXLAN, Vault como fuente de secretos); los
  identificadores reales no.
- Excepción (decisión del usuario, 2026-12-17): los nombres de servicio `<x>.service.consul` y el <!-- gitleaks:allow (describes the rule) -->
  dominio `procamora.home` sí pueden salir (ya hay CNAME públicos hacia ellos); `.gitleaks.toml`
  los permite.
- Credenciales de ejemplo (decisión del usuario, 2026-12-17): siempre los mismos marcadores en
  mayúsculas y sin adornos (`USERNAME`, `PASSWORD`, `TOKEN`, `DOMAIN`, `HOST`, `API_KEY`…), nunca
  `<PASSWORD>` ni `tu_contraseña`: así se copia el comando o el fichero y se sustituye sin borrar
  caracteres de más.
- Direcciones de ejemplo (decisión del usuario, 2026-12-17): toda la serie del homelab usa un plan
  inventado dentro de `10.0.0.0/16` (el tercer octeto es el nodo `pve0N`; `10.0.100.0/24` es la LAN
  física del CPD); la LAN de casa es `192.168.0.0/24` y la de IoT `192.168.1.0/24`. Las IP
  públicas, de RFC 5737. `.gitleaks.toml` permite `10.0.x.x`, `192.168.0.x` y `192.168.1.x`.
- Excepción: los nombres de los nodos de Proxmox (`pve0N`) se dejan tal cual en ejemplos y fotos
  (decisión del usuario, no son secretos). Al publicar fotos: fuera pizarras, papeles y lo
  personal, tapado de forma irreversible (mosaico + difuminado + ruido, no solo difuminado) y
  sin metadatos.
- El hook pre-commit (gitleaks) es la red de seguridad, no el control principal: anonimizar al
  escribir. Si salta, se corrige el dato; `gitleaks:allow` solo para una excepción deliberada.
- Un push a `dev` ya es publicar. Claude prepara commits en `dev`; **el push y el PR a `main`
  los hace el usuario** después de revisar.

## Fuente de los artículos

`../home_iac` (repo privado, solo lectura desde aquí): `docs/*.md`, `NETWORK.md`, `TODO.md` y el
código. Se explica el porqué y los problemas encontrados; el código se copia adaptado y
anonimizado, nunca se enlaza a `home_iac`.

## Formato de un artículo

- Bundle por artículo: `content/post/Homelab/<slug>/index.md` (español) e `index.en.md`
  (inglés), con sus imágenes en la misma carpeta (`![alt](diagrama.png)`).
- Front matter (como `archetypes/default.md`):

  ```yaml
  title: "..."
  description: "Una frase: qué problema resuelve"
  date: 2026-12-16T10:00:00+01:00
  slug: "..."            # el mismo en es y en
  image: cover.png       # en el bundle, o /covers/<x>.png
  draft: true            # hasta que el usuario lo dé por bueno
  categories: [Homelab]
  tags: [...]
  ```

- Estructura: problema → diseño y alternativas descartadas → pasos → fallos encontrados →
  resultado y siguientes pasos. Para quien quiera montar algo parecido: requisitos y versiones.
- Diagramas en SVG generados con `scripts/diagrams.py` (la CSP no permite Mermaid).

## Antes de dar algo por terminado

1. `make serve` y revisar el artículo en es y en (portada, imágenes, código, TOC).
2. `make check` sin errores.
3. Releer buscando datos reales que gitleaks no conoce (nombres de hosts salvo los nodos de
   Proxmox, servicios, usuarios).

## Mantenimiento

- Las personalizaciones del tema están en `layouts/` y `assets/scss/custom.scss`; al subir de
  versión mayor de Stack, compararlas con las plantillas nuevas.
- Hugo, Dart Sass y gitleaks del CI: versión + sha256 a mano (`.github/actions/hugo-build`,
  `checks.yml`); las actions y el tema los actualiza Dependabot (PR contra `dev`).
