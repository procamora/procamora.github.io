---
title: Using curl
description: The _curl_ command is designed to check a url and also allows data transfer. It uses the opensource library _libcurl_, available on every Linux distribution.
date: 2020-03-19
lastmod: 2020-03-19
slug: uso_de_curl
image: "/covers/software.png"
tags:
  - curl
  - http
  - web
  - post
  - put
  - get
  - delete
categories:
  - Software
---



The _curl_ command is designed to check a url and also allows data transfer. It uses the opensource library _libcurl_, available on every Linux distribution.




- [Basic operations](#header0)
- [HTTP with curl](#header1):
    - [Certificate management](#mark0)
    - [User Agent](#mark1)
    - [Customize headers](#mark2)
    - [Referer](#mark3)
    - [Proxy with authentication](#mark4)
    - [Cookies](#mark5)
    - [GET](#mark6)
    - [POST](#mark7)
    - [PUT](#mark8)
    - [DELETE](#mark9)
    - [PATCH](#mark10)
    - [MOVE](#mark11)
    - [OPTIONS](#mark12)
    - [MKCOL](#mark13)
- [FTP/FTPS/SFTP/SCP with curl](#header2):
    - [Download](#mark14)
    - [Upload](#mark15)
- [SMB with curl](#header3):
- [LDAP/LDAPS with curl](#header4)



The Curl command supports the following list of protocols:

- HTTP and HTTPS
- FTP and FTPS
- IMAP and IMAPS
- POP3 and POP3S
- SMB and SMBS
- SFTP
- SCP
- TELNET
- GOPHER
- LDAP and LDAPS
- SMTP and SMTPS



# Basic operations {#header0}


The command's basic syntax is the following:

```
curl [OPTIONS] [URL]
```


Some of the most relevant options are:


- -#, --progress-bar Make curl display a simple progress bar instead of the more informational standard meter.
- -b, --cookie <name=data> Supply cookie with request. If no =, then specifies the cookie file to use (see -c).
- -c, --cookie-jar <file name> File to save response cookies to.
- -d, --data <data> Send specified data in POST request. Details provided below.
- -f, --fail Fail silently (don't output HTML error form if returned).
- -F, --form <name=content> Submit form data.
- -H, --header <header> Headers to supply with request.
- -i, --include Include HTTP headers in the output.
- -I, --head Fetch headers only.
- -k, --insecure Allow insecure connections to succeed.
- -L, --location Follow redirects.
- -o, --output <file> Write output to . Can use --create-dirs in conjunction with this to create any directories specified in the -o path.
- -O, --remote-name Write output to file named like the remote file (only writes to current directory).
- -s, --silent Silent (quiet) mode. Use with -S to force it to show errors.
- -v, --verbose Provide more information (useful for debugging).
- -w, --write-out <format> Make curl display information on stdout after a completed transfer. See man page for more details on available variables. Convenient way to force curl to append a newline to output: -w "\n" (can add to ~/.curlrc).
- -X, --request The request method to use.




The request can be made from a specific IP or interface with the _--interface_ flag:


```bash
curl --interface eth0:1 http://host.com/

curl --interface 192.168.1.10 http://host.com/
```

# HTTP with curl {#header1}



It is possible to resume an interrupted download with the following command:


```bash
curl -C - -O  http://host.com/file.tar
```


We can limit the download speed with:

```bash
curl --limit-rate 200k -O http://host.com/file.tar
```

## Certificate management {#mark0}


We can check an SSL certificate with:

```bash
$ curl --cacert cacert.crt http://host.com
```





We can ignore the SSL certificate with:


```bash
curl -k http://host.com
```



## User Agent {#mark1}


We can set a specific User-Agent with the _-A_ flag:

```bash
curl -A 'Mozilla/3.0 (Win95; I)' http://host.com
```


Here is a list of valid User-Agents:

```
Mozilla/5.0 (X11; Linux x86_64; rv:58.0) Gecko/20100101 Firefox/58.0
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.132 Safari/537.36
Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:73.0) Gecko/20100101 Firefox/73.0
Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_3) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.5 Safari/605.1.15
```



## Customize headers {#mark2}


We can modify the headers with the _-H_ flag:


```bash
curl -H "Host: test.example" http://host.com/
curl -H "User-Agent:" http://host.com/
```


## Referer {#mark3}

We can indicate that we are coming from another url with the _--referer_ flag:


```bash
curl --referer http://comes-from.example.com https://host.com/
```






## Proxy with authentication {#mark4}


We can set a proxy and its credentials, if needed, with the _-u_ flag:


```bash
curl PROXY:8000 -u username:password -O http://host.com/file.tar
```


If the proxy requires a specific authentication method, the _-U_ flag has to be used:

```bash
curl PROXY:8000 -U username:password -O http://host.com/file.tar
```



## Cookies {#mark5}



We can browse using previously downloaded cookies:


```bash
curl --cookie-jar cookie.txt https://www.host.com/index.html
```


## GET {#mark6}

To use the GET method it is enough to use the command:


```bash
curl http://localhost:5000
```


## POST {#mark7}

To use the POST method you have to use _-X POST_. The data field is required, and the Content-Type can optionally be sent.





Ways to send data:

```
form urlencoded: -d "param1=value1&param2=value2" or -d @data.txt
json: -d '{"key1":"value1", "key2":"value2"}' or -d @data.json
```


The way to send a POST with a JSON body using the long flags would be:


```bash
curl --header "Content-Type: application/json" \
  --request POST \
  --data '{"username":"abc","password":"xyz"}' \
  http://localhost:5000
```


The same command but in short form would be:


```bash
curl -H "Content-Type: application/json" \
  -X POST \
  -d '{"username":"abc","password":"xyz"}' \
  http://localhost:5000
```



To send a file instead of a string, the data flag _@file_ is used:

```bash
curl -H "Content-Type: application/json" \
  -X POST \
  -d '@example.json' \
  http://localhost:5000
```


To send a POST with Content-Type www-form we can set it with the _-H_ flag or remove it, since it is curl's default Content-Type.




```bash
curl -H "Content-Type: application/x-www-form-urlencoded" \
  -X POST \
  -d 'username=abc&password=xyz' \
  http://localhost:5000
```




## PUT {#mark8}

The process is the same as with POST.



```bash
curl -H "Content-Type: application/json" \
  -X PUT \
  -d '{"username":"abc","password":"xyz"}' \
  http://localhost:5000
```




```bash
curl -H "Content-Type: application/x-www-form-urlencoded" \
  -X PUT \
  -d 'username=abc&password=xyz' \
  http://localhost:5000
```



## DELETE {#mark9}


We can delete a file with the command:

```bash
curl -X "DELETE" http://localhost:5000/file
```



## PATCH {#mark10}


```bash
curl -X PATCH http://localhost:5000/file?status=closed
```




## MOVE {#mark11}


We can move a file with the command:

```bash
curl -X MOVE --header 'Destination:http://host.org/new.txt' 'https://host.com/old.txt'
```



## OPTIONS {#mark12}


We can see the methods an HTTP server allows with the command:


```bash
curl -X OPTIONS http://localhost:5000 -i
```





## MKCOL {#mark13}

We can create a directory with the command:


```bash
curl -X MKCOL 'https://example.com/new_folder'
```



# FTP/FTPS/SFTP/SCP with curl {#header2}


## Download {#mark14}

We can download files from an FTP server with the commands:

```bash
curl -u username:password -O ftp://server_ftp/test.tar.gz

curl ftps://files.are.secure.com/secrets.txt
curl --ftp-ssl ftp://files.are.secure.com/secrets.txt # equivalent
```


We can also download files from SSH servers using SFTP or SCP with the following commands:


```bash
curl -u username sftp://example.com/etc/issue

# Private key without a passphrase
curl -u username: --key ~/.ssh/id_rsa scp://example.com/~/file.txt

# Private key with a passphrase
curl -u username: --key ~/.ssh/id_rsa --pass private_key_password scp://example.com/~/file.txt
```



## Upload {#mark15}


It is also possible to upload files to the FTP server with the _-T_ flag:


```bash
curl -u username:password -T test.tar.gz ftp://server_ftp
```



# SMB with curl {#header3}

We can download files from an SMB server with the command:

```bash
curl -u "domain\username:password" smb://server.example.com/share/file.txt
```


It is also possible to upload files to the SMB server with the _-T_ flag:


```bash
curl -T file.txt -u "domain\username:passwd" smb://server.example.com/share/
```






# LDAP/LDAPS with curl {#header4}


If the OpenLDAP library is installed, curl can be used to make requests using the _ldap://_ protocol. LDAPv3 is used by default, and LDAPv2 if that fails.


The syntax of an LDAP query is somewhat complex; for help it would be worth using [RFC 2255][rfc2255]


[rfc2255]: https://tools.ietf.org/html/rfc2255


Some example queries are the following:


```bash
# LDAP without authentication
curl -B "ldap://ldap.frontec.se/o=frontec??sub?mail=*sth.frontec.se"

# LDAP with authentication
curl -u user:passwd "ldap://ldap.frontec.se/o=frontec??sub?mail=*"
curl "ldap://user:passwd@ldap.frontec.se/o=frontec??sub?mail=*"

# Basic authentication is used by default. --basic, --ntlm or --digest
curl --ntlm "ldap://user:passwd@ldap.frontec.se/o=frontec??sub?mail=*"
```


Sources: [0][hostinger], [1][subfuzion], [2][haxx] 


[hostinger]: https://www.hostinger.es/tutoriales/comando-curl/

[subfuzion]: https://gist.github.com/subfuzion/08c5d85437d5d4f00e58

[haxx]: https://curl.haxx.se/docs/manual.html
