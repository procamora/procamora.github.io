---
title: Git tips
description: The steps I repeat with git to work with a development branch and a working branch.
date: 2019-10-08
lastmod: 2026-12-17
slug: git-tips
image: "/covers/software.png"
tags:
  - git
  - linux
  - windows
  - consola
  - programacion
  - ramas
  - repositorio
categories:
  - Software
---


# First steps: create a local and remote development branch and working branch


Create the development branch:

```bash
# Create a local development branch and switch to it
git checkout -b dev

# Create the remote development branch
git push origin dev
```

Create the working branch:

```bash
# Create a local working branch and switch to it
git checkout -b watchdog

# Create the remote working branch
git push origin watchdog
```


# Day-to-day steps


```bash
#!/bin/bash

# Commit the current work
git add .
git commit -m "upload script"
#git push origin watchdog  # with the local commit we can already merge and push straight to dev

# Merge into dev
git checkout dev
git pull origin dev
git merge watchdog
git push origin dev

# Delete the branch and create a new working branch
git branch -D watchdog
git push origin :watchdog
git checkout -b watchdog
git push origin watchdog
```
