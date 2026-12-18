---
title: Basic commands
description: 
date: 2015-11-15
lastmod: 2015-11-15
slug: comandos_basicos
image: "/covers/linux.png"
tags:
  - commands
  - apt
categories:
  - Linux
---


`adduser`: Used to add a user.

*Usage: adduser <username>

`Alias` (this one is explained well in an earlier post)

*Usage: alias name_we_give_it=’command’*

`apt-get install program_name` =  installs the package.

`apt-get remove program_name` = Removes the package. With the –purge option it also removes the installed package's configuration.

`apt-get update` = Updates the list of packages available to install.

`apt-get upgrade`  = Installs the new versions of the available packages.

`cd` = Changes directory.

*Usage: cd directory_name*

Keep reading the rest of the commands:

`chmod`: Changes file permissions.

r:read w:write x:execute
+: adds permissions -:removes permissions
u:owner g:owner's group o:others
*Usage: chmod permissions file_name*

`chown`: Changes a file's owner.

*Usage: chown <owner_name> <file_name>*

`cp`: Copies files to the given directory.

*Usage: cp source_file destination_file*

`deluser`: Removes a user account

*Usage: deluser <username>*

`exit`: Closes windows or established remote connections

`fsck`: Used to check for errors on our hard drive.

*Usage: fsck -t <fs_type> <device>*

`ftp`: File Transfer Protocol, lets you transfer files to and from remote computers.

*Usage: ftp <remote_machine>*

`grep`: Its job is to write to standard output the lines that match a pattern. It searches for patterns in files.

grep: grep <pattern_to_search> <file_names>

`ifconfig`: Get network configuration information

`kill`: Terminates a process

*Usage: kill PIDnumber*

`ls`: Lists the files and directories inside the working directory.

`make`: Creates executables from source files.

`man`: shows the manual for a program or command if one is available

*Usage: man <command_name>*


`mkdir`: Creates a new directory.

*Usage: mkdir directory_name*


`mount`: Mounts a drive.

*Usage: mount -t <filesystem> <device> <directory_name>*


`mv`: This command is used to rename a file.

*Usage: mv <file_name> <new_file_name>*


`netstat`: Shows the connections and open ports used for communication.


`poweroff`: Shuts down the computer.


`ps`: Shows information about the running processes.


`rlogin`: Connects a local host to a remote host.

*Usage: rlogin <remote_machine>*


`rm`: Removes or deletes a file.

*Usage: rm <file_path_and_name>*


`rmdir`: Removes the given directory, which must be empty.

*Usage: rmdir directory_name*


`sudo` or `su`: With this command we access the system as root.

`umount`: Unmount previously mounted drives

*Usage: umount <directory_name>*


`wc`: Counts the characters, words and lines of a text file.

*Usage: wc file_name*


`whereis`: Returns the location of the given file, if it exists.

*Usage: whereis file_name*
