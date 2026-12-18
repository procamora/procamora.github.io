---
title: Vim tips
description: 
date: 2015-08-01
lastmod: 2015-08-01
slug: tips_vim
image: "/covers/software.png"
tags:
  - linunx
  - vim
categories:
  - Software
---

## Edit mode
###### enable editing
`i` or `o`


## Basic operations
###### Quit
`:q`

###### Quit without confirmation
`:q!`

###### Quit saving without confirmation
`:wq!`

###### Save to a file x
`:w fichero.txt`

###### Closes the current file and opens x
:e fichero.txt`


## Copy, cut, paste
###### Visual mode
`v`

###### Cut
`c`

###### Copy
`y`

###### Paste
`p`


## Text operators
###### delete line
`dd`

###### undo last change
`u`

###### redo last change
`CTRL+R`

###### lowercase the line
`guu`

###### uppercase the line
`gUU`

###### go to line 'num'
`:num`

###### Show line numbers
`:set number`

###### go to the beginning
`gg`

###### go to the end
`G`

###### ASCII, hex and octal code
`ga`


## Search and replace
###### search
`/word`
>"n" or "N" to go forward or backward

###### replace
`:%s/text1/text2/g`
> "g" selects all matches


## Internal commands
###### Run an internal command
`:!ls`

###### Pause editing
`:shell`	then	  `exit`

###### Compile
`:make`	`:cc`



## Advanced features
###### Split the screen vertically
`:split fichero.txt`

###### Split the screen horizontally
`:vsplit fichero.txt`

###### Switch between screens
`CTRL+W + arrow key`

###### Create tabs
`:tabnew fichero.txt`

###### Move between tabs
`:tabn`  or  `:tabnext`  or  `gt`

###### Autocomplete system
`starting character + CTRL+N`

###### Removes blank lines
`:g/^\s*$/d`

###### Detects a badly closed brace
`{}`
