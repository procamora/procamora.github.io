---
title: Using chmod
description: 
date: 2015-11-04
lastmod: 2015-11-04
slug: comando_chmod
image: "/covers/linux.png"
tags:
  - chmod
  - permissions
categories:
  - Linux
---


###### chmod is used to change the permissions of files and directories

`chmod [options] mode[,mode] file`

For this we need to be clear about the different user groups:
```
u: owner of the file
g: group the file's owner belongs to
o: all other users
a: every type of user (owner, group and others)
```


We also need to know the letter that each permission type is abbreviated with:
```
r: refers to read permission
w: refers to write permission
x: refers to execute permission
```



```
 - - - = 0 no permission at all
 - - x = 1 execute permission only
 - w - = 2 write permission only
 - w x = 3 write and execute permissions
 r - - = 4 read permission only
 r - x = 5 read and execute permissions
 r w - = 6 read and write permissions
 r w x = 7 all permissions set: read, write and execute
```
