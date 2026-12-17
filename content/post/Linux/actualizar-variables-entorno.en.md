---
title: Update environment variables
description: The goal is to change the operating system's path. The PATH is the system variable the operating system uses to find the executables needed from the command line or the Terminal window.
date: 2015-12-16
lastmod: 2015-12-16
slug: actualizar-variables-entorno
image: "/covers/linux.png"
tags:
  - windows
  - linux
  - path
categories:
  - Linux
---



## Introduction:

The goal is to change the operating system's path.
The PATH is the system variable the operating system uses to find the executables needed from the command line or the Terminal window.
The system's PATH variable can be set using the system utility in the Windows control panel, or in the shell's startup file on Linux and Solaris.


## Linux

To check all the environment variables, Linux has the `env` command

Some important variables are:

```bash
SHELL=/bin/bash        (the shell type in use)
TERM=xterm             (the default terminal program)
USER=pi                (the username)
PWD=/home/pi           (the user's default path)
LANG=es_ES.utf8        (the language character set)
DESKTOP_SESSION=KDE    (the desktop environment)
PATH=/usr/local/bin:/usr/bin:/bin:/usr/local/sbin:/usr/sbin:/sbin      (the PATH)
```

To check the value of a specific one we use `echo`
```bash
echo $PATH
```

#### Where are the PATH configuration files?

The global system files are in:
```bash
/etc/profile
/etc/profile.d/
/etc/.bashrc
```

and the user-space files:
```bash
~/.bashrc
~/.bash_profile
~/.zshrc
```


### Console

We have two ways to change the PATH, one permanent and one temporary that will be lost once the system is shut down

#### Temporary way

In the terminal we enter the command:
```bash
PATH=/opt/test/:$PATH
```
Where we have to change `/opt/test/` for the directory we want to add to the PATH

#### Permanent way

1. Edit the startup file (~/.bashrc)
2. Change the PATH variable
    ```bash
    PATH=/opt/test/:$PATH
    ```
3. `export PATH`
4. Save and close the file


## Windows

Windows lets you change the PATH both graphically and from the console.


###Console

```bash
SET PATH=%PATH%;C:\Program Files\Java\jdk1.8.0_65\bin
```

### Gui

1. In Search, find and select: System (Control Panel)
2. Click the Advanced system settings link.
3. Click Environment Variables. In the System variables section, find the PATH environment variable and select it. Click Edit. If the PATH environment variable does not exist, click New.
4. In the Edit System Variable window (or New System Variable), you need to set the value of the PATH environment variable. Click OK. Close all the other windows by clicking OK.
5. Open the command prompt window again and run the java code.





Sources: [0][java] [1][0]
[java]: https://www.java.com/es/download/help/path.xml
[0]: https://rootsudo.wordpress.com/2014/04/06/el-path-la-ruta-de-linux-variables-de-entorno/
