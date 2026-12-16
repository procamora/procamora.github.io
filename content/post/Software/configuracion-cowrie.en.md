---
title: Cowrie setup
description: Basic setup of the Cowrie honeypot in Docker
date: 2018-10-29
lastmod: 2026-12-17
slug: cowrie-setup
image: "/covers/software.png"
tags:
  - docker
  - cowrie
  - linux
categories:
  - Software
---

> **Note (2026):** the `ouspg/cowrie` image used in this article has not been updated since 2016. The project's official image is now [`cowrie/cowrie`](https://hub.docker.com/r/cowrie/cowrie), and its configuration has changed; check the [Cowrie documentation](https://docs.cowrie.org/) before deploying it.


# Requirements

Docker must be installed.


# Pulling the image and creating the container

To pull the image and create the container:


```bash
docker pull ouspg/cowrie
docker run -dit -p 2222:2222 -p 2223:2223 -v $(pwd)/dl:/home/cowrie/cowrie/dl -v $(pwd)/log:/home/cowrie/cowrie/log ouspg/cowrie
```


To open a shell in the running container:

```bash
docker exec -it [CONTAINER_ID] sh
```

> vim is not installed, only vi. All the files are in the current directory.


If the container is stopped and we want to start it again:

```bash
docker start [CONTAINER_ID]
```


# Logging to an SQLite database

To store the logs in an SQLite database, we connect to the container and uncomment the `[output_sqlite]` section of _cowrie.cfg_ (around line 348 in my version):

```bash
[output_sqlite]                                                   
db_file = log/cowrie.db # Careful: by default it is saved in the current directory, not in log
```

This creates an empty database at the path we gave. Now we have to create the tables. We do it from the host, since the directory is mounted as a volume in the container:

```bash
sqlite3 cowrie.db < sqlite3.sql
```


The sqlite3.sql file is:

```sql
CREATE TABLE IF NOT EXISTS `auth` (
  `id` INTEGER PRIMARY KEY,
  `session` char(32) NOT NULL,
  `success` tinyint(1) NOT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL,
  `timestamp` datetime NOT NULL
) ;

CREATE TABLE IF NOT EXISTS `clients` (
  `id` INTEGER PRIMARY KEY,
  `version` varchar(50) NOT NULL
) ;

CREATE TABLE IF NOT EXISTS `input` (
  `id` INTEGER PRIMARY KEY,
  `session` char(32) NOT NULL,
  `timestamp` datetime NOT NULL,
  `realm` varchar(50) default NULL,
  `success` tinyint(1) default NULL,
  `input` text NOT NULL
) ;
CREATE INDEX input_index ON input(session, timestamp, realm);

CREATE TABLE IF NOT EXISTS `sensors` (
  `id` INTEGER PRIMARY KEY,
  `ip` varchar(15) NOT NULL
) ;

CREATE TABLE IF NOT EXISTS `sessions` (
  `id` char(32) NOT NULL PRIMARY KEY,
  `starttime` datetime NOT NULL,
  `endtime` datetime default NULL,
  `sensor` int(4) NOT NULL,
  `ip` varchar(15) NOT NULL default '',
  `termsize` varchar(7) default NULL,
  `client` int(4) default NULL
) ;
CREATE INDEX sessions_index ON sessions(starttime, sensor);

CREATE TABLE IF NOT EXISTS `ttylog` (
  `id` INTEGER PRIMARY KEY,
  `session` char(32) NOT NULL,
  `ttylog` varchar(100) NOT NULL,
  `size` int(11) NOT NULL
) ;

CREATE TABLE IF NOT EXISTS `downloads` (
  `id` INTEGER PRIMARY KEY,
  `session` CHAR( 32 ) NOT NULL,
  `timestamp` datetime NOT NULL,
  `url` text NOT NULL,
  `outfile` text NOT NULL,
  `shasum` varchar(64) default NULL
) ;
CREATE INDEX downloads_index ON downloads(session, timestamp);

CREATE TABLE IF NOT EXISTS `keyfingerprints` (
  `id` INTEGER PRIMARY KEY,
  `session` CHAR( 32 ) NOT NULL,
  `username` varchar(100) NOT NULL,
  `fingerprint` varchar(100) NOT NULL
) ;
```
