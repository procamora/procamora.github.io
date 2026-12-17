---
title: Using rc.local
description: Below */etc* there is the **rc.d** directory, which in turn has a directory for each runlevel, so we have *rc0.d*, *rc1.d*, *rc2.d*, *rc3.d*, etc.
date: 2015-11-02
lastmod: 2015-11-02
slug: rc_local
image: "/covers/linux.png"
tags:
  - console
  - init.d
categories:
  - Linux
---


## The rc directories

Below */etc* there is the **rc.d** directory, which in turn has a directory for each runlevel, so we have *rc0.d*, *rc1.d*, *rc2.d*, *rc3.d*, etc. There are some distros where these directories are located directly in */etc*. As you can imagine, each of these directories holds scripts (or rather links to scripts) that point to the *init.d* directory; so the init command (whether run manually or when the system starts) will read, depending on the given level, each of the links or shortcuts in the matching directory.

Now, a typical (partial) example of these directories could be the following, taken from rc3.d
```
lrwxrwxrwx   1 root root    7 Oct 20 20:05 K22dbus -> ../init.d/dbus
lrwxrwxrwx   1 root root    9 Oct 20 20:05 K22resmgr -> ../init.d/resmgr
lrwxrwxrwx   1 root root    8 Oct 20 20:05 K24fbset -> ../init.d/fbset
lrwxrwxrwx   1 root root    9 Oct 20 20:05 K24random -> ../init.d/random
lrwxrwxrwx   1 root root    8 Oct 20 18:23 S01fbset -> ../init.d/fbset
lrwxrwxrwx   1 root root    9 Oct 20 18:22 S01random -> ../init.d/random
lrwxrwxrwx   1 root root    7 Oct 20 18:29 S03dbus -> ../init.d/dbus
lrwxrwxrwx   1 root root    9 Oct 20 18:23 S03resmgr -> ../init.d/resmgr
lrwxrwxrwx   1 root root   12 Oct 20 18:24 S04boot.udev -> ../init.d/boot.udev
lrwxrwxrwx   1 root root   10 Oct 20 21:16 S05network -> ../init.d/network
lrwxrwxrwx   1 root root    9 Oct 20 18:23 S06syslog -> ../init.d/syslog
```


Notice that they are all links to the init.d directory, which as we already saw is where the startup scripts for services or servers actually live. Also, all the links start with K (kill) or S (start); so it is easy to work out that the ones starting with K are scripts that will receive the stop argument, and the ones starting with S the start one, that is, they are started. This great simplicity gives a huge amount of power when setting up services, since it is enough to add or remove links with the given format to customise the runlevels however we like.

After the K or S comes a sequential number, usually followed by the name of the service it affects; the sequential number is simply the order in which the scripts will be read, first the K ones starting from 01 onward, and then the S ones. So, for example, if we do not want samba to start at runlevel 3, it would be enough to delete its link in this directory:

`pwd`
```
/etc/rc.d/rc3.d
```

`rm S54smb`

And that's it, the samba server will no longer start when we enter this runlevel. On the other hand, if what we want is to start (or stop) a service, it is enough to create its link in the matching directory:

`pwd`
```
/etc/rc.d/rc5.d
```

`ln -s /etc/rc.d/init.d/mysql S90mysql

`ls -l S90mysql
```
lrwxrwxrwx   1 root root    9 Oct 20 18:23 S90mysql -> ../init.d/mysql
```

With this, the next time we start the machine or switch to runlevel 5 with init, the MySQL database server will also be started. The number 90 is chosen at random between 01 and 99; it is simply the order in which the services will be started or stopped.
