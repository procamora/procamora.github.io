---
title: Using apt
description: Basic apt-get commands to install, remove and search for packages.
date: 2015-11-03
lastmod: 2015-11-03
slug: comando_apt
image: "/covers/linux.png"
tags:
  - linux
  - apt
categories:
  - Linux
---

## APT-GET

######Install a package:
`sudo apt-get install <package> `


######Remove a package:
`sudo apt-get remove <package> `


######Remove a package including its configuration files:
`sudo apt-get purge <package> `


######Automatically remove packages that are no longer in use:
`sudo apt-get autoremove `


######Update a package to the latest version available in the repository:
`sudo apt-get update <package>`


######Update the system. It will update every package that has a newer version within the installed distribution branch:
`sudo apt-get upgrade`


######Update the whole distribution. It will update our system to the next available version of the distribution:
`sudo apt-get dist-upgrade`


######Download only a package's sources, to work on them manually:
`sudo apt-get source <package>`


######Clean caches, downloaded packages, etc:
`sudo apt-get clean`

`sudo apt-get autoclean`


######Check that we have no unmet dependencies:
`sudo sudo apt-get check`


## APT-CACHE

######Search for a package in the repositories; you can give a pattern, a regular expression, the exact package name, etc:
`sudo apt-cache search <package>`


######Show information about a specific package (package name, version, dependencies…):
`sudo apt-cache showpkg <package>`


######Show the package information including the description, package info such as its website, bug tracker page…
`sudo apt-cache show <package>`


######Show a package's dependencies:
`sudo apt-cache depends <package>`


######Show the names of every package installed on the system:
`sudo apt-cache pkgnames`
