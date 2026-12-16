---
title: "Let's Encrypt DNS Wildcard"
description: Cómo generar con Let's Encrypt un certificado TLS wildcard para un dominio usando el reto DNS.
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


En este post veremos cómo generar con Let's Encrypt un certificado TLS wildcard para un dominio usando el reto DNS.


Usaremos este tipo de configuración por dos motivos:

- Reto DNS: en nuestro router no podemos abrir los puertos que necesita certbot para el reto HTTP (80 y 443).
- Wildcard: un único certificado `*.procamora.com` sirve para todos nuestros servicios, sin emitir uno por cada nombre. Let's Encrypt solo emite certificados wildcard con el reto DNS, así que necesitamos poder crear registros TXT en el dominio.



## Instalación

- Fedora: `sudo dnf install certbot`

- macOS: `brew install certbot`

Podemos encontrar el resto de documentación sobre instalación y uso en la [documentación oficial][certbot_eff].


[certbot_eff]: https://certbot.eff.org/instructions?ws=nginx&os=osx&tab=standard


Los comandos ejecutados en este post se han realizado con la siguiente versión de certbot:

```bash
sudo certbot --version
certbot 2.4.0
```

## Generación del certificado

El comando a ejecutar sería el siguiente:


```bash
sudo certbot certonly --manual --preferred-challenges=dns --email tu_correo_electronico --server https://acme-v02.api.letsencrypt.org/directory --agree-tos -d '*.procamora.com'
```

En el caso de que se quiera ejecutar sin ser root, se deben pasar estos parámetros:

```
--config-dir=./config/ --work-dir=./work/ --logs-dir=./logs/
```


> El dominio va entre comillas: sin ellas, zsh intenta expandir el `*` como un patrón de ficheros y falla con el error `zsh: no matches found: *.procamora.com`.

Este comando es interactivo y nos hará una serie de preguntas, una de ellas es que creemos un registro TXT en nuestro dominio, para verificar que somos los dueños de este. Esto lo realizamos con el servicio con el que tengamos comprado el dominio.


```
Please deploy a DNS TXT record under the name:

_acme-challenge.procamora.com.

with the following value:

aRyhYI-l8bP_bGCC2tF20RuWLbepjZzshG8rIu3ABtM
```


![dondominio](/images/2023/letsencrypt_dns_wildcard_dondominio.png)


Una vez creado, debería de propagarse el cambio en segundos o minutos, dependiendo de nuestro proveedor de DNS. Podemos verificar que se creó bien la entrada TXT con cualquiera de los siguientes comandos:


```bash
dig -t txt +short _acme-challenge.procamora.com
host -t txt _acme-challenge.procamora.com
```

Si todo ha ido bien, se crearán los certificados en las siguientes rutas (las proporciona el script, pueden cambiar dependiendo del sistema).

```
Successfully received certificate.
Certificate is saved at: /etc/letsencrypt/live/procamora.com/fullchain.pem
Key is saved at:         /etc/letsencrypt/live/procamora.com/privkey.pem
This certificate expires on 2023-06-25.
These files will be updated when the certificate renews.
```

Certbot también nos avisa de que este certificado **no se renovará solo**:

```
NEXT STEPS:
- This certificate will not be renewed automatically. Autorenewal of --manual certificates requires the use of an authentication hook script (--manual-auth-hook) but one was not provided. To renew this certificate, repeat this same certbot command before the certificate's expiry date.
```


## Renovación

Con `--manual`, `certbot renew` no puede renovar el certificado: no sabe crear el registro TXT. Hay dos opciones:

- **Renovarlo a mano**: repetir el mismo comando antes de que caduque (90 días) y volver a crear el registro TXT.
- **Automatizarlo**: que certbot cree el registro TXT por la API de nuestro proveedor de DNS. Se hace con un plugin de DNS si existe para nuestro proveedor (por ejemplo, `certbot-dns-cloudflare` o `certbot-dns-route53`) o con un script propio en `--manual-auth-hook` (y `--manual-cleanup-hook` para borrarlo después). Certbot guarda el plugin o los hooks en la configuración de renovación, así que basta con emitir el certificado una vez de esta forma.

Con la renovación automatizada, ya podemos programar `certbot renew` en un cron:

```bash
echo "0 12 */15 * *   root    certbot renew -q" | sudo tee -a /etc/cron.d/letsencrypt
```

> `certbot renew` solo renueva los certificados a los que les quedan menos de 30 días, así que se puede lanzar a menudo sin problema. Yo lo ejecuto cada 15 días porque este servidor no siempre está encendido; si el tuyo lo está, mejor dos veces al día, como recomienda la documentación oficial:

```bash
echo "0 0,12 * * * root $(command -v python3) -c 'import random; import time; time.sleep(random.random() * 3600)' && sudo $(command -v certbot) renew -q" | sudo tee -a /etc/crontab > /dev/null
```


## Nginx Proxy Manager


El último paso sería usar el certificado, en mi caso personal uso Nginx Proxy Manager por la facilidad que me proporciona para la gestión de hosts y ACLs.

![nginx](/images/2023/letsencrypt_dns_wildcard_nginx.png)


