---
title: Enable the Delete key
description: "It seems the combination to use on GNOME Shell versions is: CTRL + delete if you want files to go through the trash, or SHIFT + delete if you want to delete files or folders directly."
date: 2015-12-27
lastmod: 2015-12-27
slug: activarteclasuprimir
image: "/covers/linux.png"
tags:
  - linux
  - gnome shell
categories:
  - Linux
---



It seems the combination to use on GNOME Shell versions is: CTRL + delete if you want files to go through the trash, or SHIFT + delete if you want to delete files or folders directly.

On modern editions of this desktop (GNOME Shell 3.6 and above) a simple way to do it is by following the method suggested in the Arch wiki, which consists of editing the hidden file in our home directory `~/.config/nautilus/accels` (a backup of the file before touching it is never a bad idea..)

We need to change the line:
1
	
`; (gtk_accel_path "<Actions>/DirViewActions/Trash" "<Primary>Delete")`

by uncommenting it, removing the semicolon (;) at the start of the line and removing the part that says <Primary>, so that it ends up like this, as shown in the screenshot:
1
	
`(gtk_accel_path "<Actions>/DirViewActions/Trash" "Delete")`

Afterwards we just have to save the changes, restart nautilus and we will have our delete key enabled :-)

It should be said that this change does not disable any keyboard shortcuts you had set up before.


Sources: [1][0]
[0]: http://lamiradadelreplicante.com/2014/11/17/activar-la-tecla-suprimir-en-gnome-shell/
