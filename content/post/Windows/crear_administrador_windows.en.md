---
title: Create an administrator from the console
description: 
date: 2015-09-10
lastmod: 2015-09-10
slug: crear_administrador_windows
image: "/covers/windows.png"
tags:
  - windows
  - consola
categories:
  - Windows
---


## To create an administrator user from the console:

###### 1. Create a user
`net user /add SuperAdmin`

###### 2. Add the new user to the *Administrators* group
`net localgroup administrators SuperAdmin /add`

> On a Spanish Windows the group is called `administradores`.

###### 3. Set a password for the new user
`net user SuperAdmin "PASSWORD"`
