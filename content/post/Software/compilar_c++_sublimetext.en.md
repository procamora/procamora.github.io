---
title: Compile C++ with Sublime Text 2
description: In this post we will see how to configure Sublime Text 2 so that pressing ctrl + b compiles and runs our C++ application.
date: 2015-12-23
lastmod: 2015-12-23
slug: compilar_c++_sublimetext
image: "/covers/software.png"
tags:
  - sublimetext
  - c++
categories:
  - Software
---


In this post we will see how to configure Sublime Text 2 so that pressing **ctrl + b** compiles and runs our C++ application.

The first thing to do is start Sublime Text; once that is done, go to `Tools -> Build System -> New Build System`... This will open a small file with a few lines written in JSON, so we have to copy the following code and paste it into this file.

In my case the path is: `%AppData%\Sublime Text 2\Packages\User`

```json
//Windows
{
	"cmd" : ["g++", "-Wall", "$file_name", "-o", "${file_base_name}.exe", "&&", "${file_base_name}.exe"],
	"selector": "source.c++",
	"shell" : true,
	"working_dir" : "$file_path"
}

//Linux
{
	"cmd" : ["g++", "-Wall", "$file_name", "-o", "${file_base_name}", "&&", "${file_base_name}"],
	"selector": "source.c++",
	"shell" : true,
	"working_dir" : "$file_path"
}
```

Once that is done, we save the file in the folder Sublime Text suggests, and give it a descriptive name such as C++.sublime-build; **make sure the file extension is .sublime-build.**

And with that we are done; to compile and run our C++ programs all you have to do is go to `Tools -> Build System` and choose the name of the file you just edited.

Sources: [1][0]


[0]: http://ayudasprogramacionweb.blogspot.com.es/2012/12/compilar-y-ejecutar-cpp-desde-sublime-text.html
