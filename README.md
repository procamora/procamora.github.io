# procamora.github.io

Web personal ([www.procamora.com](https://www.procamora.com)): artículos sobre Linux,
ciberseguridad y el homelab. Hugo + tema [Stack](https://github.com/CaiJimmy/hugo-theme-stack)
como módulo de Hugo, publicada en GitHub Pages.

## Ramas y entornos

| Rama | Dónde se ve | Workflow |
|------|-------------|----------|
| `dev` | https://dev.procamora.com (Cloudflare Pages, con borradores, `noindex`) | `preview.yml` |
| `main` | https://www.procamora.com (GitHub Pages) | `deploy.yml` |

Se trabaja en `dev`; a producción se pasa con un PR `dev` → `main`. Los dos despliegues
pasan antes por `checks.yml` y no publican nada si falla.

> El repositorio es público: **un push a `dev` ya es publicar**, aunque la web no cambie.

## Puesta en marcha (una vez por clon)

```bash
brew install hugo gitleaks lychee zizmor go exiftool
# Dart Sass: https://github.com/sass/dart-sass/releases (brew no lo da en Mac Intel)
make setup        # activa el hook pre-commit (gitleaks + metadatos de imágenes)
```

Opcional y solo en local: `~/.config/gitleaks/homelab.toml` con las subredes y dominios
exactos de casa. El hook lo usa si existe; nunca se sube al repo.

## Uso

```bash
make serve          # http://localhost:1313 con borradores
make check          # lo mismo que el CI: secretos, build, enlaces internos, workflows
make update-theme   # última versión de Stack (Dependabot también abre PR semanal)
```

## Comprobaciones

- **Secretos y datos del homelab** (`.gitleaks.toml`): reglas por defecto de gitleaks más IPs
  privadas/CGNAT, dominios internos (`.home`, `.consul`, `.lan`, `.internal`), rutas y tokens de
  Vault. En el hook pre-commit y en el CI (solo los commits nuevos). En los artículos, los
  ejemplos usan rangos de documentación (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`) y
  `example.com`; una excepción deliberada se marca en su línea con `gitleaks:allow`.
- **Imágenes sin metadatos** (`scripts/check-image-metadata.py`, exiftool): ni GPS, ni cámara,
  ni fechas, ni autor, ni programa, ni XMP/IPTC; solo los datos técnicos para dibujarla. En el
  hook (imágenes añadidas) y en el CI (todas). Para limpiar una:
  `exiftool -all= -tagsfromfile @ -icc_profile -orientation -overwrite_original <img>`.
- **Build** con versiones fijadas de Hugo y Dart Sass (versión + sha256 en
  `.github/actions/hugo-build/action.yml`).
- **Enlaces internos** (lychee, bloquea) y **externos** (`links.yml`, semanal, avisa por correo
  si falla). Los rotos antiguos conocidos están en `.lycheeignore`.
- **Workflows** con zizmor; actions fijadas por SHA, actualizadas por Dependabot.

## Personalizaciones del tema

Fuera del módulo, para que actualizar Stack no las pise (revisarlas al subir de versión mayor):

- `layouts/_partials/article/components/details.html`: copia de la de Stack v4 + los botones.
- `layouts/_partials/article/components/actions.html`: "Editar en GitHub" y "Descargar PDF".
- `layouts/404.html`: gif propio.
- `assets/scss/custom.scss`: Lato servida desde la web (`static/fonts/lato/`, licencia OFL),
  estilos de los botones y de impresión.
- `layouts/_partials/head/custom-font.html`: sustituye la carga desde Google Fonts.
- `layouts/_partials/sidebar/left.html`: copia de la de Stack v4.0.4; cada parte del título
  separada por ` · ` va en su línea.
- `layouts/_partials/head/custom.html`: hreflang, Cloudflare Web Analytics, JSON-LD, imagen
  por defecto al compartir (`static/img/og-default.<idioma>.png`) y la CSP.

**PDF**: el botón usa el "Guardar como PDF" del navegador con estilos de impresión; no se
genera ni se guarda nada. Los PDF antiguos de `static/pdf/` se borraron (2026-12-17) porque nada los enlazaba; el
script `generate_pdf/` se conserva solo como referencia.

## Cabeceras de seguridad

Producción sigue en GitHub Pages, que no permite cabeceras propias. No se pasa a Cloudflare
porque los días de partido las operadoras bloquean rangos de IP de Cloudflare en España y la
web dejaría de verse. Por eso:

- **Producción**: CSP y `referrer` como `<meta>` (`head/custom.html`). Con 'unsafe-inline' en
  scripts (el tema los usa en línea), pero ningún script, marco o conexión puede venir de un
  dominio que no esté en la lista. Al añadir un servicio externo, añadirlo ahí.
- **Concesión**: sin HSTS, `frame-ancestors`/`X-Frame-Options` ni `X-Content-Type-Options`
  (solo existen como cabecera). Riesgo bajo: web estática, sin login ni formularios, y GitHub
  ya redirige a HTTPS.
- **Vista previa** (`dev.procamora.com`, Cloudflare Pages): además, todas las cabeceras en
  `_headers`, que escribe `preview.yml`.

## Configuración en Cloudflare y GitHub (Terraform, repo `home_iac`)

- `terraform/cloudflare/35_pages_web_preview.tf`: proyecto de Pages `procamora-web-dev`, dominio
  `dev.procamora.com` y su DNS.
- `terraform/github/`: entorno `preview` (solo rama `dev`) con el secreto `CLOUDFLARE_API_TOKEN`
  (token con solo *Cloudflare Pages › Edit*, desde Vault) y las variables `CLOUDFLARE_ACCOUNT_ID`
  y `CF_PAGES_PROJECT`; y el ruleset de `main`: solo por PR, con los tres jobs de `checks.yml`
  en verde, sin force push ni borrado.

Nada de esto se toca a mano en la web de GitHub: el siguiente `apply` lo revertiría.
