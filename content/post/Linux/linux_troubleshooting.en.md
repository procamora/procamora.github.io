---
title: Linux troubleshooting
description: The ip command is used to assign an address to a network interface and/or configure network interface parameters on Linux operating systems. This command replaces the old, now deprecated ifconfig command on modern Linux distributions.
date: 2020-03-15
lastmod: 2020-03-15
slug: linux_troubleshooting
image: "/covers/linux.png"
tags:
  - ip
  - arp
  - vlan
  - bridge
  - netplan
  - troubleshooting
  - dns
  - route
  - systemd
  - dig
categories:
  - Linux
---




- [Interface management](#header1):
    - [Managing IP addresses](#mark0)
    - [Configuring physical and logical devices](#mark1)
    - [Managing ARP](#mark2)
    - [Configuring a MACsec device](#mark3)
- [Routing](#header2):
    - [Viewing the system's routes](#mark20)
    - [Adding static routes](#mark21)
    - [Deleting static routes](#mark22)
    - [Making routes persistent](#mark23)
- [Domain Name System or DNS](#header3):
    - [smallpdf](#mark5)
- [General summary](#header4)
- [Final conclusion](#header5)



Iproute2 is a package of utilities developed by Alexey Kuznetsov. This package is a set of very powerful tools to manage network interfaces and connections on Linux systems.

This package completely replaces the functionality found in ifconfig, route, and arp, and extends it, reaching features similar to those provided by devices dedicated exclusively to routing and traffic control.

This package can be found included in Debian and RedHat distributions with kernel versions above 2.2.


The _ip_ command is used to assign an address to a network interface and/or configure network interface parameters on Linux operating systems. This command replaces the old, now deprecated _ifconfig_ command on modern Linux distributions. A curious thing about this command is that you do not need to type it in full; abbreviations work correctly as long as there is no ambiguity with others, as happens with Cisco commands.



# Interface management {#header1}



## Managing IP addresses {#mark0}


We can see the interface configuration with the _ip address_ command. It can also be written in a shortened way:


```bash
# View interfaces
ip address

# Shortened form
ip a
ip addr

# enp0s3 interface
ip address show enp0s3
```


We can also add and remove interfaces with the _add_ and _del_ arguments. When adding an IP, if one already exists a new "virtual" IP address will be added.


```bash
# Add an IP
sudo ip address add 192.168.1.105/24 dev enp0s3

# Delete an IP
sudo ip address del 192.168.1.105/24 dev enp0s3
```



## Configuring physical and logical devices {#mark1}

Interfaces are managed with the _ip link_ command. With this command we can "physically" change the interfaces, bringing them down and up.


```bash
# Bring the interface up
sudo ip link set enp0s3 up

# Bring the interface down
sudo ip link set enp0s3 down
```


New interfaces can also be created; some of these interfaces are: bridge, can, macvlan, vlan, macsec, etc. For example, we can create a bridge interface and add interfaces to that bridge as follows:



```bash
sudo ip link add br0 type bridge
sudo ip link set enp0s3 master br0
sudo ip link set enp0s8 master br0
sudo ip link set enp0s9 master br0
```


The interfaces associated with each bridge can be seen with the following command:



```bash
bridge link
```

VLANs associated with an interface can also be created with the following command:


```bash
sudo ip link add link enp0s3 name enp0s3.50 type vlan id 50
```


Sources: [0][redhat], [1][ibiblio], [2][archlinux]

[redhat]: https://developers.redhat.com/blog/2018/10/22/introduction-to-linux-interfaces-for-virtual-networking/

[ibiblio]: https://www.ibiblio.org/pub/linux/docs/LuCaS/Presentaciones/200103hispalinux/eric/html/interfaces.html

[archlinux]: https://wiki.archlinux.org/index.php/VLAN




## Managing ARP {#mark2}


To view the ARP table we have the _ip neigh_ command.


```bash
ip neigh show
```

The last column shows the neighbor's state, which can be one of these:

- REACHABLE: the ARP entry is valid and there is connectivity.
- STALE: the ARP entry is valid but there is no connectivity.
- FAILED: there is no connectivity and the MAC has not been detected.
- DELAY: waiting for confirmation after a packet was sent.


It can also be quite interesting to pin the ARP table to prevent MAC spoofing against us; this is done with:


```bash
# To avoid conflicts, the interface needs to be brought down or its IP removed
sudo ip addr flush dev enp0s3

# We assign the MAC associated with the IP
sudo ip neigh add 192.168.1.1 lladdr 00:00:5e:00:53:01 nud permanent dev enp0s3

# We request the IPs again
sudo netplan apply
```


To delete an entry it would be:

```bash
sudo ip neigh del 192.168.1.1 dev enp0s3
```



To clear the ARP table, or delete a single entry, it would be:

```bash
sudo ip -s -s neigh flush all
sudo ip -s -s neigh flush 192.168.1.1
```




Sources: [0][eltallerdelbit], [1][rmrf]


[eltallerdelbit]: https://eltallerdelbit.com/rtnetlink-answers-file-exists/

[rmrf]: https://web.archive.org/web/20260520032954/https://rm-rf.es/control-de-tablas-arp-con-el-comando-ip/







## Configuring a MACsec device {#mark3}



MACsec is an IEEE standard (IEEE 802.1AE) for MAC security, introduced in 2006. It defines a way to establish a protocol-independent connection between two hosts with data confidentiality, authenticity and/or integrity, using GCM-AES-128. MACsec operates at the Ethernet layer and, as such, is a layer 2 protocol, which means it is designed to protect traffic within a layer 2 network, including DHCP or ARP requests. It does not compete with other security solutions such as IPsec (layer 3) or TLS (layer 4), since all those solutions are used for their own specific use cases.


> IMPORTANT: I HAVE NOT TESTED THIS YET


```bash
sudo ip link add macsec0 link eth1 type macsec
```



Sources: [0][bootlin]


[bootlin]: https://bootlin.com/blog/network-traffic-encryption-in-linux-using-macsec-and-hardware-offloading/










# Routing {#header2}


A static route is nothing more than a way to specify traffic that should not go through the default gateway. The _ip_ command can be used to add a static route to a different network that cannot be reached through its default gateway. For example, the VPN gateway.


## Viewing the system's routes {#mark20}

We can see the system's default routes with the _ip route_ command.

```bash
ip route show
```


A more detailed debug can also be done by asking the system to tell us which IP and interface a packet will leave through, given a destination IP. (Note, it cannot resolve an FQDN.)


```bash
ip route get 192.168.1.1

ip route get 8.8.8.8
```



## Adding static routes {#mark21}

The syntax to add static routes is the following:

> _ip route add {NETWORK/MASK} via {GATEWAYIP}_

> _ip route add {NETWORK/MASK} dev {INTERFACE}_

> _ip route add default {NETWORK/MASK} dev {INTERFACE}_

> _ip route add default {NETWORK/MASK} via {GATEWAYIP}_



For example, below you can see how a network's traffic is routed through the vlan.100 interface, and how traffic for a host is sent through the enp0s3 interface.


```bash
# NETWORK
sudo ip route add 10.0.3.0/24 via 10.0.1.1 dev vlan.100

# HOST
sudo ip route add 10.0.3.5 via 10.0.1.1 dev enp0s3
```




## Deleting static routes {#mark22}

The syntax to add static routes is the following:


> _sudo ip route add default via {NETWORK/MASK} dev {INTERFACE}_

> _sudo ip route del default_


```bash
sudo ip route del 10.0.3.0/24 via 10.0.1.1 dev vlan.100

sudo ip route del default
```





## Making routes persistent {#mark23}


The commands mentioned above are volatile, and they are deleted when the computer is restarted. The routes could be made persistent as follows:


### Persistent routing on (RHEL, Fedora, CentOS)


In the /etc/sysconfig/network-scripts/ directory, a file has to be created for each host interface, where the file name will be the interface name. In our case, this will be route-enp0s3.



In our case we have to add the following lines to the _/etc/sysconfig/network-scripts/route-enps03_ file:

```
10.0.2.0/32 via 192.168.0.1
10.0.2.15  via 192.168.0.1
```


We save the file and restart the NetworkManager service:

```bash
sudo systemctl restart NetworkManager
```

Sources: [0][mytcpip], [1][linuxtechi]

[mytcpip]: https://web.archive.org/web/20191121062317/https://mytcpip.com/2019/05/05/ubuntu-18-04-y-netplan-tutorial-rapido-de-los-cambios-de-networking/

[linuxtechi]: https://www.linuxtechi.com/add-delete-static-route-linux-ip-command/



### Persistent routing on (Debian, Ubuntu)




> STILL TO BE WRITTEN, WITH NETPLAN












# Domain Name System or DNS {#header3}




 cat /etc/resolv.conf

sudo ss -lpunta 

 systemd-resolve --status




 dig www.mytcip.com
to see the server 127.0.0.53





systemd-resolve --statistics
sudo systemd-resolve --flush-caches
systemd-resolve --statistics



THE DNS CONFIGURATION PART MIGHT POSSIBLY GO IN NETPLAN


https://wiki.archlinux.org/title/Systemd-resolved_(Espa%C3%B1ol)



sudo apt install resolvconf
https://www.systeminside.net/como-soluciono-resolucion-dns-ubuntu/






https://web.archive.org/web/20250525222616/https://moss.sh/es/configuracion-problematica-systemd-resolved/





[ip COMMAND Cheat Sheet for Red Hat Enterprise Linux][cheat]



[cheat]: /downloads/rh_ip_command_cheatsheet_1214_jcs_print.pdf
