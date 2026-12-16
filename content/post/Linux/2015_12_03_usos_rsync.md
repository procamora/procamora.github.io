---
title: Uso de Rsync
description: Opciones y ejemplos de rsync para sincronizar ficheros y directorios en local o con otro equipo.
date: 2015-12-03
lastmod: 2026-12-17
slug: 2015_12_03_usorsync
image: "/covers/linux.png"
tags:
  - rsync
  - command
categories:
  - Linux
---


rsync es una herramienta para sincronizar los ficheros y directorios que tenemos almacenados en un sitio en otro diferente minimizando la transferencia de datos.

### Uso

`rsync [OPTION] SRC DEST`

### Opciones básicas
```
-r: Modo recursivo.
-l: Mantiene los enlaces simbólicos.
-p: Mantiene los permisos en archivos y subdirectorios.
-t: Mantiene la hora y fecha.
-g: Mantiene el grupo.
-o: Mantiene el dueño (owner).
-D: Mantiene los archivos de dispositivo (root).
-a: Es el modo Archive. (Usar a es lo mismo que poner -rlptgoD).

-t: Preserva los tiempos de modificación de los archivos que están siendo transferidos.
-q: Suprime todos los mensajes que no sean de error,es contrario a -v.
-d: Copia los archivos de un directorio sin utilizar recursividad para copiar los directorios internos.
-l: Copia los symlinks como symlinks
-L: Copia los archivo a los que un symlink está apuntando cuando encuentre un symlink.
-W: Copia los archivos enteros, sin el algoritmo delta-transfer (que solo envía las partes modificadas).
-h: Muestra la información que provee rsync en un formato más legible (K's, M's, G's). 
-m: No envía los directorios vacíos.
-z: Comprime los datos durante la transferencia.
-n: Simula la ejecución sin cambiar nada (--dry-run), para ver qué haría el comando.

--update:   No sobrescribe los ficheros del destino que sean más recientes que los del origen
--progress: Muestra el progreso de los archivos que están siendo transferidos.
--delete:   Borra del destino los ficheros que ya no existen en el origen (sincroniza)

--exclude=PATTERN:   Excluir archivos que coinciden con la expresión PATTERN
--exclude-from=FILE: Obtener el conjunto de expresiones del archivo especificado por FILE
--include=PATTERN:   No excluir los archivos que coinciden con la expresión PATTERN
--include-from=FILE: Obtener el conjunto de expresiones del archivo especificado por FILE
--files-from=FILE:   Incluir los archivos especificados en el archivo FILE

```

#### include-from
    el carácter + indica incluir
    el carácter - indica excluir
    / matchea con el directorio /
    /* matchea con todos los archivos en /
    /** matchea con todos los archivos y directorios en /
    /*** matchea con todos los archivos y directorios en / e incluso también con /
    el - * al final indica que lo que no ha sido aceptado hasta entonces se excluya

```
+ */
+ /etc/ssh/*
+ /var/log/*
- *
```
#### exclude-from
```
*.lnk
*.regtrans-ms
*.DAT*
*.dat*
*.LOG*
*.log*
```

### Equipo local a equipo remoto

Copia archivos mientras muestra el progreso para cada copia.
```bash
rsync -avz --progress /tmp/ user@server.com:/home/pi/algo/
```

Copia los archivos inferiores en tamaño a 10Mb y superiores a 1MB.
```bash
rsync -avz --max-size='10240k' --min-size='1024k' ~/Documentos user@server.com:/home/pi/algo/
```

### Equipo remoto a equipo local

Copia solo los ficheros .zip. El orden importa: rsync aplica la primera regla que coincide, así que primero se incluyen los directorios (`*/`, para poder recorrerlos) y los .zip, y al final se excluye todo lo demás.
```bash
rsync -avz --include='*/' --include='*.zip' --exclude='*' user@server.com:/home/pi/algo/ /media/hd2/mibackup
```
 
Con un equipo remoto, rsync usa ssh por defecto, así que los datos viajan cifrados. Con `-e` se puede indicar explícitamente o pasarle opciones a ssh:
```bash
rsync -avz -e ssh user@server.com:/home/pi/algo/ /media/hd2/mibackup/
```

### Local
El que uso habitualmente: copia en modo archive para sincronizar directorios, muestra el progreso de cada copia, muestra la información en formato legible y no envía directorios vacíos. Las rutas son de Windows con Cygwin.
```bash
rsync -av -hm --delete --progress --exclude-from 'exclude.txt' "/cygdrive/c/Users/" /cygdrive/l/BackUp/
```


### Rsync con clave privada
Para usar una clave SSH concreta, se le pasa a ssh con `-e`:
```bash
rsync -avz -e "ssh -i ~/.ssh/id_ed25519" /tmp/ user@server.com:/home/pi/algo/
```
Para automatizar copias con una clave sin contraseña, conviene limitar en el servidor lo que puede hacer esa clave ([ejemplo con `command=` en authorized_keys](http://troy.jdmz.net/rsync/index.html)).

## Importante
1. La barra final en el directorio de origen cambia el resultado:

    ```bash
    rsync -av /src/foo /dest     # copia el directorio foo: crea /dest/foo
    rsync -av /src/foo/ /dest    # copia lo que hay dentro de foo directamente en /dest
    ```

2. En windows en vez de escribir `C:\`  -> `/cygdrive/c/` .

3. Usar siempre rutas absolutas.

4. Usar el parámetro `-n` antes de lanzar un comando con `--delete`, para ver qué borraría sin borrar nada.

Fuente: [0][0] [1][1]

[0]: http://blog.elhacker.net/2014/02/ejemplos-rsync-para-hacer-copias-de-seguridad-remotas-backup.html
[1]: https://web.archive.org/web/20210731032335/http://www.vicente-navarro.com/blog/2008/01/13/backups-con-rsync/