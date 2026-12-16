---
title: Emdee five for life Writeup HackTheBox Web Challenge
description: HTB web challenge
date: 2019-12-01
lastmod: 2019-12-01
slug: emdee-five-for-life-writeup-hackthebox-web-challenge
image: "/covers/htb.png"
tags:
  - hackthebox
  - writeup
  - web
  - http
  - burp
  - python
  - post
categories:
  - HTB
---


The challenge description is:


```
Can you encrypt fast enough? 
```

The site gives us a string and asks us to submit its MD5 hash.


![Login](/images/2019/Emdee_login.png)


If we submit it from the browser we get _Too slow!_, so we need a script that does it faster.

Looking at the traffic, the only request is a POST whose form contains the hash of the string. So in principle we just need a GET to fetch the string, compute the hash and POST it to get the flag. That first attempt failed, so I took a closer look at the traffic.


![Login](/images/2019/Emdee_fail.png)


The headers include a cookie, in both the GET and the POST, which may be why the POST fails.

        Cookie pair: PHPSESSID=fnroeunk08h8hl7v0ubhn4bcr6


So I updated the code to send the cookies with the POST. This is the code:


```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import hashlib
import re

regex = "<h3 align='center'>(.*)</h3>"


def encrypt_md5(string: str) -> str:
    result = hashlib.md5(string.encode())
    return result.hexdigest()


# GET the page to obtain the value to hash
response = requests.get('http://docker.hackthebox.eu:32246/')


# Build the POST request
response_regex = re.search(regex, response.text)
form = {'hash': encrypt_md5(response_regex.group(1))}
response_post = requests.post('http://docker.hackthebox.eu:32246/', data=form, cookies=response.cookies)


print(response_post)
print(response_post.text)
```


Running it prints the following output, which contains the flag. Note that I ran it several times and it sometimes still said it was too slow, so the timeout is very short.


```html
<html>
<head>
<title>emdee five for life</title>
</head>
<body style="background-color:powderblue;">
<h1 align='center'>MD5 encrypt this string</h1><h3 align='center'>d3FXG8iZJs19dw6HkUXi</h3><p align='center'>HTB{N1c3_ScrIpt1nG_B0i!}</p><center><form action="" method="post">
<input type="text" name="hash" placeholder="MD5" align='center'></input>
</br>
<input type="submit" value="Submit"></input>
</form></center>
</body>
</html>
```
