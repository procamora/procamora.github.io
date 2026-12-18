---
title: Netplan
description: Netplan is Linux's new network configuration utility. It is based on creating a text file following the YAML specification. This file has to be located in the _/etc/netplan_ directory. By default, the _50-cloud-init.yaml_ file is created, which will have the first interface set to DHCP, unless otherwise indicated during installation.
date: 2020-03-15
lastmod: 2020-03-15
slug: netplan
image: "/covers/linux.png"
tags:
  - netplan
  - network
  - networking
  - ipv4
  - ipv6
  - interfaces
  - ip
  - static
  - dhcp
  - vlan
categories:
  - Linux
---


Netplan is Linux's new network configuration utility. It is based on creating a text file following the YAML specification. This file has to be located in the _/etc/netplan_ directory. By default, the _50-cloud-init.yaml_ file is created, which will have the first interface set to DHCP, unless otherwise indicated during installation.


> It is worth noting that YAML does not work well with tabs, and that although there is no formal specification for how to format the files, my recommendation is to use spaces and to separate each subsection from its parent by two spaces.
It is also worth noting that it allows a wide range of formats when specifying the settings; they can often be written in either a single-line or a multi-line format.


![netplan](/images/2019/netplan_design_overview.svg)



To change the interfaces, the recommended approach is to change that file's extension, so netplan does not recognize it, and create a new one, for example _01-netcfg.yaml_. This file is the one that should hold the whole interface configuration, although a different file can be created for each interface.




> If the same interface is in different files and an IP is assigned to it in each one, several virtual IPs will be created.





Keep in mind that netplan supports two ways of configuring the host:

- NetworkManager: used when we have a graphical environment or let it handle the configuration.
- Systemd-networkd: used when we have no graphical environment or when we do the configuration manually.


Below you can see an example of how these are specified:


```yaml
# Network Manager option
network:
  version: 2
  renderer: NetworkManager

# Systemd-networkd option
network:
  version: 2
  renderer: networkd
```


# IPv4


Below is an example of a configuration file with three interfaces. The configuration for these interfaces can also be seen in the following table:


| INTERFACE | IP | VLAN 
|----------|----------|------
| enp0s3 | 10.0.2.16 | No
| enp0s8 | 10.0.1.11 | 100
| enp0s9 | DHCP | No





```yaml
# This file describe the network interfaces avaliable on your system
# For more information, see netplan(5)

network:
  version: 2
  renderer: networkd
  ethernets:
    # STATIC IP
    enp0s3:
      dhcp4: no
      dhcp6: no
      addresses: [10.0.2.16/24]
      gateway4: 10.0.2.2
      nameservers:
        search: [localhost]
        addresses: [1.1.1.1, 9.9.9.9]
```




```yaml
# This file describe the network interfaces avaliable on your system
# For more information, see netplan(5)

network:
  version: 2
  renderer: networkd
  ethernets:
    # IP with VLAN
    enp0s8: {}
    # IP with DHCP
  vlans:
    vlans.100:
      ip: 100
      link: enp0s8
      addresses: [10.0.1.11/24]
```




```yaml
# This file describe the network interfaces avaliable on your system
# For more information, see netplan(5)

network:
  version: 2
  renderer: networkd
  ethernets:
    enp0s9:
      dhcp4: true
```







The complete file would be the following:



```yaml
# This file describe the network interfaces avaliable on your system
# For more information, see netplan(5)

network:
  version: 2
  renderer: networkd
  ethernets:
    # STATIC IP
    enp0s3:
      dhcp4: no
      dhcp6: no
      addresses: [10.0.2.16/24]
      gateway4: 10.0.2.2
      nameservers:
        search: [localhost]
        addresses: [1.1.1.1, 9.9.9.9]
    # IP with VLAN
    enp0s8: {}
    # IP with DHCP
    enp0s9:
      dhcp4: true
  vlans:
    vlans.100:
      ip: 100
      link: enp0s8
      addresses: [10.0.1.11/24]
```




# IPv6

IPv6 addresses can also be configured; the setup is practically the same, you just need to keep two changes in mind:

- The format in which the IP addresses are entered: instead of being put on a single line, they have to be written one line per IP address.
- The IPv6 address has to be put inside quotes.


> I do not know why these changes are needed, but it is the only way it has worked for me in my tests.





```yaml
# This file describe the network interfaces avaliable on your system
# For more information, see netplan(5)

network:
  version: 2
  renderer: networkd
  ethernets:
    # STATIC IP
    enp0s3:
      dhcp4: no
      dhcp6: no
      addresses:
        - 10.0.2.16/24
        - "3bb7::15/64"
      gateway4: 10.0.2.2
      gateway6: "3fb7::1"
      nameservers:
        search: [localhost]
        addresses: [1.1.1.1, 9.9.9.9]
    # IP with VLAN
    enp0s8: {}
    # IP with DHCP
    enp0s9:
      dhcp4: true
  vlans:
    vlans.100:
      ip: 100
      link: enp0s8
      addresses: [10.0.1.11/24]
```




If IPv6 is not going to be used, the best approach is to disable it; this can be done temporarily with the following commands


```bash
sudo sysctl -w net.ipv6.conf.all.disable_ipv6=1
sudo sysctl -w net.ipv6.conf.default.disable_ipv6=1
```



To make the changes persistent, the following lines would have to be added to the _/etc/sysctl.conf_ file:


```
net.ipv6.conf.all.disable_ipv6=1
net.ipv6.conf.default.disable_ipv6=1
```



# Applying changes

Once the necessary configuration has been done, you can check that the file is written correctly and apply the changes with the following commands:


```bash
# Check the configuration
netplan --debug generate

# Apply the changes
netplan --debug apply
```




# Sources


Sources: [1][netplan], [2][netplan_examples], [3][mytcpip]



[netplan]: https://netplan.io/

[netplan_examples]: https://netplan.io/examples

[mytcpip]:  https://web.archive.org/web/20191121062317/https://mytcpip.com/2019/05/05/ubuntu-18-04-y-netplan-tutorial-rapido-de-los-cambios-de-networking/
