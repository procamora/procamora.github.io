---
title: Configure pure-ftpd
description: 
date: 2015-08-03
lastmod: 2015-08-03
slug: pure_ftpd
image: "/covers/software.png"
tags:
  - linux
  - ftp
  - pureftpd
categories:
  - Software
---





###### 0. Install the necessary packages
`apt-get install pure-ftpd pureadmin`


###### 1. Create a user and group for the FTP
`sudo groupadd ftpgroup`

`sudo useradd -g ftpgroup -d /dev/null -s /etc ftpuser`


###### 2. Create a directory for the FTP
`sudo mkdir /home/ftp`


###### 3. Create an FTP user
`sudo pure-pw useradd usuario -u ftpuser -d /home/ftp`


###### 4. Create the user database
`sudo pure-pw mkdb`


###### 5. Make a link to the PureDB file
`sudo ln -s /etc/pure-ftpd/conf/PureDB /etc/pure-ftpd/auth/PureDB`


###### 6. Deny access to anonymous
`sudo echo yes > /etc/pure-ftpd/conf/NoAnonymous`


###### 7. Deny PAM authentication
`sudo echo no > /etc/pure-ftpd/conf/PAMAuthentication`


#####Some additional settings would be:
###### 8. Limit the number of users
`sudo echo 10 > /etc/pure-ftpd/conf/MaxClientsNumber`


###### 9. Do not allow showing hidden files
`sudo echo no > /etc/pure-ftpd/conf/DisplayDotFiles`


###### 10. Deny reading and writing hidden files
`sudo echo yes > /etc/pure-ftpd/conf/ProhibitDotFilesRead`

`sudo echo yes > /etc/pure-ftpd/conf/ProhibitDotFilesWrite`


###### 11. We forbid running chmod
`sudo echo yes > /etc/pure-ftpd/conf/NoChmod`


###### 12. Restart the service
`sudo invoke-rc.d pure-ftpd restart`


######11. We check that the configuration matches what we did
`sudo pure-pw show usuario`


And now we can enjoy our FTP!



Monitoring can be done through the console or graphically

`sudo pure-ftpwho`
`sudo pureadmin`
