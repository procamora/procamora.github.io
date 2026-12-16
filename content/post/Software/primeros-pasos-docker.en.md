---
title: Getting started with Docker
description: First steps installing and using Docker
date: 2018-10-26
lastmod: 2026-12-17
slug: docker-getting-started
image: "/covers/software.png"
tags:
  - docker
  - linux
  - cowrie
categories:
  - Software
---

First steps installing and using Docker.

> **Note (2026):** this article is from 2018. On Fedora 41 or later (dnf5) the repository is added with `dnf config-manager addrepo --from-repofile=https://download.docker.com/linux/fedora/docker-ce.repo`; see the [Docker documentation](https://docs.docker.com/engine/install/fedora/).


# Installation and setup

As root:

```bash
dnf config-manager --add-repo https://download.docker.com/linux/fedora/docker-ce.repo
dnf install docker-ce
usermod -aG docker procamora
newgrp docker # "refreshes" the group without logging out
systemctl enable docker
systemctl start docker
docker run hello-world # Check that it works
```

> **Careful with the `docker` group:** its members can start a container that mounts the host's `/`, so it amounts to passwordless root. Only add trusted users on personal machines; on servers, use `sudo docker` or [rootless Docker](https://docs.docker.com/engine/security/rootless/).


# Search for the image you need

```bash
docker search cowrie
```


# Pull the images you need

> The `ouspg/cowrie` image has not been updated since 2016; the official one is now `cowrie/cowrie` (more in [Cowrie setup](/en/p/cowrie-setup/)).

```bash
docker pull ouspg/cowrie
docker pull kalilinux/kali-rolling
```


# List the available images

```bash
docker images
```


# Create a container (only the first time)

```bash
docker run [IMAGE]
docker run hello-world
docker run -it -p 2222:2222 -p 2223:2223 cowrie/cowrie
docker run -it -p 8081:80 httpd # Host port 8081, container port 80
docker run -it --name="webserver" -p 8081:80 httpd # Give it a name
docker run -it kalilinux/kali-rolling /bin/bash # Also opens a shell in the container
docker run -dit -p 2222:2222 -p 2223:2223 -v $(pwd)/dl:/home/cowrie/cowrie/dl -v $(pwd)/log:/home/cowrie/cowrie/log ouspg/cowrie # -d runs it in the background, -v mounts volumes between the host and the container
```


# Start an existing container

```bash
docker ps -a   # List the containers
docker start [CONTAINER_ID]
docker start e7d1b0de6fe9
```


# Open a shell in a running container

```bash
docker ps -a
docker exec -it [CONTAINER_ID] bash
docker exec -it e7d1b0de6fe9 bash 
```


# Remove a container

```bash
docker ps -a   # List the containers
docker rm [CONTAINER_ID]
docker rm e7d1b0de6fe9
```


# Remove a downloaded image

```bash
docker images
docker rmi [IMAGE]
docker rmi httpd
```


# Tag an image

```bash
docker tag httpd a/b:latest
```


# Save a container as an image

```bash
docker commit [CONTAINER_ID] httpd_mod
```


# Get a container's IP

```bash
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' [CONTAINER_ID]
```


# Log in to cowrie

```bash
docker run -dit -p 2222:2222 -p 2223:2223 -v $(pwd)/dl:/home/cowrie/cowrie/dl -v $(pwd)/log:/home/cowrie/cowrie/log ouspg/cowrie

ssh root@172.17.0.2 -p 2222  # Docker default bridge network (gitleaks:allow)
```
