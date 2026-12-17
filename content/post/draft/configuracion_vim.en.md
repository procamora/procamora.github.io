---
title: Vim configuration
description: Sometimes when working with yaml files or similar (netplan, Dockerfile, docker-compose, etc) that are sensitive to indentation, it can be useful to configure vim to use spaces for indentation with the desired amount, this is done as follows.
date: 2020-03-15
lastmod: 2020-03-15
slug: configuracion_vim
image: "/covers/htb.png"
tags:
  - linux
  - vim
categories:
  - Software
---



Sometimes when working with yaml files or similar (netplan, Dockerfile, docker-compose, etc) that are sensitive to indentation, it can be useful to configure vim to use spaces for indentation with the desired amount; this is done as follows:





```
:filetype plugin indent on

# Force indentation to be 2 characters (spaces)
:set shiftwidth=2
:set expandtab
```





It can also be useful to enable a kind of "debug mode" to see all the special characters, which is enabled as follows:



```
:set listchars=eol:¬,tab:>·,trail:~,extends:>,precedes:<,space:␣
:set list
```




Sources: [0][ident], [1][show_chars]


[ident]: https://stackoverflow.com/questions/234564/tab-key-4-spaces-and-auto-indent-after-curly-braces-in-vim
[show_chars]: https://stackoverflow.com/questions/1675688/make-vim-show-all-white-spaces-as-a-character
