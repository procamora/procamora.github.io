---
title: Setting up the Raspberry Pi 4
description: 
date: 2020-09-11
lastmod: 2020-09-11
slug: configuracion_de_la_raspberry_pi_4
image: "/covers/linux.png"
tags:
  - debian
  - raspbian
  - raspberry
  - pi
  - backuppc
  - ssh
  - apt
  - transmission
  - zsh
  - crontab
  - fstab
  - systemd
  - insync
  - openvpn
  - vpn
categories:
  - Linux
---




To create the Raspbian image we will run:


```bash
sudo dd bs=4M if=2020-08-20-raspios-buster-armhf-lite.img of=/dev/sdh conv=fsync status=progress
sudo sync
# mount at /run/media/procamora/boot/
touch /run/media/procamora/boot/ssh
sudo sync
```


# Installation and initial setup



The first thing we are going to do is check whether the locale settings are properly configured, so as to avoid possible errors when updating and installing new programs. To do this we will run the _locale_ command and see whether all the environment variables are set; if any of them is empty we will run:


```bash
export LANGUAGE=en_US.UTF-8
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
sudo dpkg-reconfigure locales
sudo locale-gen en_US.UTF-8
```

> The ones that are usually empty are: LANGUAGE and LC_ALL.





Once the locales are properly configured we can update the repository, the packages and the firmware with the commands:




```bash
sudo apt update && sudo apt dist-upgrade -y
sudo reboot

# A reboot is recommended

#sudo rpi-update # not recommended
sudo reboot
```







export LC_ALL=C.UTF-8   ## IMPORTANT FOR descomprime_rar.py TO WORK



## Initial setup


Once the whole system is updated, we proceed to run the command and go level by level through all the Raspberry's configuration options:

```bash
sudo raspi-config
```


    
1. Change User Password (Change password for the 'pi' user)



2. Network Options (Configure network settings)
N1 Hostname
N2 Wi-Fi
N3 Network interfaces names (disable predicrable network interfaces)

3. Boot Options (Configure options for start-up)


4. Localisation Options (Set up language and regional settings to match your location)
I1 Change Locale
    en_US.UTF-8 UTF-8
    Default en_US.UTF-8
I2 Change Timezone
    Europe > Madrid
I3 Change Keyborad Layaout
I4 Change Wi-fi Country

5. Interfacing Options
Disable everything except SSH
P2 SSH enable


7. Advanced Options (Configure advanced settings)
A1 Expand Filesystem (Ensures that all of the SD card storage is available to the OS)






## Installing packages


The packages we are always going to need are the following:

```bash
sudo apt install -y vim encfs rsync zsh git python3 python3-pip python3-dev trash-cli screen gcc make \
 cmake sshfs expect smbclient tar tcpdump htop build-essential wget curl tmux raspberrypi-kernel \
 raspberrypi-kernel-headers atop
``` 


If we want to install all the services, we will need the packages:



```bash
sudo apt install -y samba transmission-daemon transmission-cli transmission-common wakeonlan vsftpd apache2 apache2-utils libapache2-mod-perl2 par2 perl zlib1g zlib1g-dev rrdtool perl-doc libarchive-zip-perl libfile-listing-perl libxml-rss-perl libcgi-session-perl libacl1-dev pwgen libapache2-mod-php mariadb-server mariadb-client openssl php php-imagick php-common php-curl php-gd php-imap php-intl php-json php-mbstring php-mysql php-ssh2 php-xml php-zip php-apcu bzip2 jq inetutils-ping php-smbclient coreutils php-ldap mlocate php-apcu php-http-request
```


 


## zsh configuration


To configure the environment with _zsh_ we will use the script I developed that automates the whole process:


```
git clone https://github.com/procamora/custom_workspace
cd custom_workspace
./custom_workspace.sh zsh
```






## hosts file


```bash
git clone https://github.com/StevenBlack/hosts 
pip3 install --user -r hosts/requirements.txt

echo "# Custom host records are listed here.
192.168.1.1     router
192.168.1.71    rp4 backuppc.procamora.com owncloud.procamora.com procamora.myvnc.com
192.168.1.72    zero
192.168.1.73    rp3
192.168.1.74    win10
192.168.1.75    xiaomi
192.168.1.76    huawei
192.168.1.77    mia1
192.168.1.78    4770k
# End of custom host records.
" > hosts/myhosts

python3 hosts/testUpdateHostsFile.py
sudo python3 hosts/updateHostsFile.py --auto --replace > /dev/null # Takes about 15 seconds
```




## crontab file


```
# Example of job definition:
# .---------------- minute (0 - 59)
# | .------------- hour (0 - 23)
# | |       .---------- day of month (1 - 31)
# | |       | .------- month (1 - 12) OR jan,feb,mar,apr ...
# | |       | | .---- day of week (0 - 6) (Sunday=0 or 7) OR sun,mon,tue,wed,thu,fri,sat
# | |       | | |
# * *       * * *   user    command to be executed

#SERIES MANAGER
*/20 *      * * *   pi      cd /home/pi/series_manager/ && python3 /home/pi/series_manager/app/utils/descarga_automatica_cli.py >> /tmp/descargas.log 2>&1
0 *         * * *   pi      cd /home/pi/series_manager/ && python3 /home/pi/series_manager/app/utils/descomprime_rar.py  >> /tmp/unrar.log 2>&1

# Maintenance
*/15 *      * * *   pi      find /home/pi/scripts/ -type f ! -executable -regex '.*\.\(sh\|py\|exp\)' -exec chmod u+x {} \;
30 22       * * *   pi      cd /home/pi/decrypt_gdrive/ && bash rsync_rp3.sh > /tmp/rsync.log 2>&1
#0 *        * * *   pi      cd /home/pi/scripts && python3 /home/pi/scripts/insync.py  >> /tmp/insync.log 2>&1
#*/15 *      * * *   pi      sudo find /media/HDD/* -type d -prune -print | grep -v backup | sed -r 's/\s+/\\ /g' | xargs chmod 755 -R
#*/15 *      * * *   pi      sudo find /media/HDD/* -type d -prune -print | grep -v backup | sed -r 's/\s+/\\ /g' | xargs chown pi:pi -R

#HOME AUTOMATION
#20 8       * * *   pi      /home/pi/tg/bin/telegram-cli -e 'msg domotica_pablo "/modo_automatico on 23"' >/tmp/tg_on.log 2>/tmp/tg_on_err.log
#30 8       * * *   pi      /home/pi/tg/bin/telegram-cli -e 'msg domotica_pablo "/set_rele off"' >/tmp/tg_off.log 2>/tmp/tg_on_err.log

##PERSONAL WIKI
*/15 *      * * *   pi      cd /home/pi/wiki/ && bash pushgit.sh 1 >> /tmp/wiki_cont 2>&1

# Bots
#* *         * * *   root    sudo systemctl -q is-active mio_bot_recordatorios.service && echo YES   || sudo systemctl restart mio_bot_recordatorios.service
* *         * * *   root    sudo systemctl -q is-active mio_bot_common_ports.service && echo YES    || sudo systemctl restart mio_bot_common_ports.service
* *         * * *   root    sudo systemctl -q is-active mio_bot_dictionary.service && echo YES      || sudo systemctl restart mio_bot_dictionary.service
* *         * * *   root    sudo systemctl -q is-active mio_bot_minitrue.service && echo YES        || sudo systemctl restart mio_bot_minitrue.service
* *         * * *   root    sudo systemctl -q is-active mio_bot_series_manager.service && echo YES  || sudo systemctl restart mio_bot_series_manager.service
```


## fstab file


```bash
echo "UUID=1eb2f592-bee9-462d-9ac5-263870d2c04a       /media/HDD      btrfs                    defaults        0 0" | sudo tee -a /etc/fstab

sudo mkdir -p /media/HDD
sudo mount -a
```




## Private key management

To leave the SSH directory with the right permissions we run:


```bash
eval "$(ssh-agent -s)"

mkdir -p ~/.ssh
chmod 700 ~/.ssh

touch ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys  # remove the unneeded permissions
```



If we want to generate an SSH certificate for services without a password we can run the following commands, but it is better to use the one I already have generated, which is already added on the rest of the hosts.


```bash
ssh-keygen -t rsa -b 1024 -f ~/.ssh/services -N "" -q -C "key used for automation service connections"
ssh-add ~/.ssh/services    # enter the password and the key is now loaded
ssh-add -l


ssh-copy-id -i ~/.ssh/services root@zero
ssh-copy-id -i ~/.ssh/services pi@zero

ssh-copy-id -i ~/.ssh/services root@4770k
ssh-copy-id -i ~/.ssh/services procamora@4770k
```



## Swap

Raspberry OS usually comes configured with 100Mb of swap, which is sometimes not enough; we can increase it to 2Gb with the following commands:


```bash
cat /proc/meminfo | grep Swap
sudo sed -i "s/CONF_SWAPSIZE=[[:digit:]]\+/CONF_SWAPSIZE=2048/" /etc/dphys-swapfile
sudo dphys-swapfile setup
sudo dphys-swapfile swapon
cat /proc/meminfo | grep Swap
```






## Transmission

Installing Transmission requires a bit more permission configuration, since if we leave the default permissions, when accessing via sshfs with the pi user we will find that we don't have permission to delete the downloads.

The first step will be to install the service and enable it to start with the system; once this is done we stop it and configure it. It is very important to stop it, since if the file is modified while it is running, the modified file will get overwritten and the original file will be kept.

```bash
sudo apt-get install transmission-daemon transmission-cli
sudo systemctl enable transmission-daemon.service
sudo systemctl stop transmission-daemon.service
```

Once the service is stopped, we can now modify the _/etc/transmission-daemon/settings.json_ file. Below is my configuration file with the most relevant parts:


- _"rpc-username": "pi"_: The user to access through the web interface.
- _"rpc-password": "raspberry"_: The plaintext password to access; once it starts it will be replaced by its SHA1.
- _"watch-dir-enabled": true_: Enable automatically adding all the torrents found in a directory
- _"watch-dir": "/home/pi/Downloads"_: Directory from which all torrents are automatically added.
- _"download-dir": "/media/HDD"_: Directory where downloads are saved once completed.
- _"incomplete-dir": "/media/HDD/tmp"_: Directory where downloads are kept during the download process.
- _"umask": 2_: So that the permissions on the downloads are 775.

```bash
echo '{
    "alt-speed-down": 20000,
    "alt-speed-enabled": false,
    "alt-speed-time-begin": 540,
    "alt-speed-time-day": 127,
    "alt-speed-time-enabled": false,
    "alt-speed-time-end": 1020,
    "alt-speed-up": 500,
    "bind-address-ipv4": "0.0.0.0",
    "bind-address-ipv6": "::",
    "blocklist-enabled": false,
    "blocklist-url": "https://github.com/sahsu/transmission-blocklist/releases/download/1.0.0/blocklist.gz",
    "cache-size-mb": 4,
    "dht-enabled": true,
    "download-dir": "/media/HDD",
    "download-limit": 100,
    "download-limit-enabled": 0,
    "download-queue-enabled": true,
    "download-queue-size": 6,
    "encryption": 1,
    "idle-seeding-limit": 30,
    "idle-seeding-limit-enabled": true,
    "incomplete-dir": "/media/HDD/tmp",
    "incomplete-dir-enabled": true,
    "lpd-enabled": false,
    "max-peers-global": 200,
    "message-level": 1,
    "open-file-limit": 32,
    "peer-congestion-algorithm": "",
    "peer-id-ttl-hours": 6,
    "peer-limit-global": 200,
    "peer-limit-per-torrent": 50,
    "peer-port": 51413,
    "peer-port-random-high": 65535,
    "peer-port-random-low": 49152,
    "peer-port-random-on-start": false,
    "peer-socket-tos": "default",
    "pex-enabled": true,
    "port-forwarding-enabled": false,
    "preallocation": 1,
    "prefetch-enabled": true,
    "queue-stalled-enabled": true,
    "queue-stalled-minutes": 30,
    "ratio-limit": 1,
    "ratio-limit-enabled": true,
    "rename-partial-files": true,
    "rpc-authentication-required": true,
    "rpc-bind-address": "0.0.0.0",
    "rpc-enabled": true,
    "rpc-host-whitelist": "",
    "rpc-host-whitelist-enabled": false,
    "rpc-password": "raspberry",
    "rpc-port": 9091,
    "rpc-url": "/transmission/",
    "rpc-username": "pi",
    "rpc-whitelist": "0.0.0.0",
    "rpc-whitelist-enabled": false,
    "scrape-paused-torrents-enabled": true,
    "script-torrent-done-enabled": false,
    "script-torrent-done-filename": "",
    "seed-queue-enabled": false,
    "seed-queue-size": 10,
    "speed-limit-down": 600,
    "speed-limit-down-enabled": false,
    "speed-limit-up": 750,
    "speed-limit-up-enabled": false,
    "start-added-torrents": true,
    "trash-original-torrent-files": true,
    "umask": 2,
    "upload-limit": 100,
    "upload-limit-enabled": false,
    "upload-slots-per-torrent": 14,
    "utp-enabled": true,
    "watch-dir": "/home/pi/Downloads",
    "watch-dir-enabled": true
}' | sudo tee /etc/transmission-daemon/settings.json
```


The next step is to set up the necessary permissions for everything to work correctly, keeping in mind that the disk will be accessed by several users, and it has to be possible to write and delete data.

To do this we will create the _hdd_ group, into which we will put the users that need access to the disk, which will be _pi_, _debian-transmission_ and _backuppc_ (if used). The pi user will have the group added as secondary, but the _debian-transmission_ user will have this group set as its primary group, so that when it downloads torrents it sets the _hdd_ group's permissions on them, and the rest of the users therefore get permissions over them.

Finally we are going to set the permissions on the disk to 775, to indicate that the users in the _hdd_ group have full control:


```bash
sudo addgroup hdd
sudo usermod -a -G hdd pi
sudo usermod -g hdd debian-transmission # the primary group of debian-transmission has to be HDD so that pi can delete files
sudo usermod -a -G hdd www-data 
sudo usermod -a -G hdd backuppc # careful, it may not exist yet
sudo usermod -a -G www-data backuppc


sudo chown pi:hdd /media/HDD/
sudo chmod 755 /media/
sudo chmod 775 /media/HDD/ -R

mkdir -p /home/pi/Downloads
sudo chown pi:hdd /home/pi/Downloads -R          # debian-transmission needs permission to read torrents
sudo chmod 775 /home/pi/Downloads

```





Once the service is configured, we can now start it; it is important to do a _start_ and not a _restart_, since this way the plaintext password will be replaced by its hash.


```bash
sudo systemctl start transmission-daemon.service
```


# owncloud


```bash
echo "ServerName 127.0.0.1" | sudo tee -a /etc/apache2/apache2.conf

my_lang=$(cat /etc/default/locale | grep LANG | awk -F = '{print $2}')
sudo sed -E -i.back "s/LANG\=(.*)$/LANG=$my_lang/g" /etc/apache2/envvars



# Create a Virtual Host Configuration
FILE="/etc/apache2/sites-available/owncloud.conf"
echo 'Alias /owncloud "/var/www/owncloud/"

<Directory /var/www/owncloud/>
  Options +FollowSymlinks
  AllowOverride All

 <IfModule mod_dav.c>
  Dav off
 </IfModule>

 SetEnv HOME /var/www/owncloud
 SetEnv HTTP_HOME /var/www/owncloud
</Directory>' | sudo tee $FILE


sudo a2ensite owncloud.conf
sudo a2enmod dir env headers mime rewrite setenvif
sudo systemctl restart apache2


#Configure the Database
sudo mysql -u root -e "CREATE DATABASE IF NOT EXISTS owncloud; \
GRANT ALL PRIVILEGES ON owncloud.* \
  TO owncloud@localhost \
  IDENTIFIED BY 'ppu908#m1'";


# Download owncloud
cd /var/www
sudo wget https://download.owncloud.org/community/owncloud-complete-20200731.tar.bz2
sudo tar -xjf owncloud-complete-20200731.tar.bz2

sudo chown www-data:www-data /var/www/owncloud/ -R
cd /var/www/owncloud/


sudo mkdir -p /media/HDD/owncloudData/
sudo chown www-data:hdd /media/HDD/owncloudData/
sudo chmod 700 /media/HDD/owncloudData/


firefox http://192.168.1.71/owncloud/

#CONFIG OWNCLOUD
#owncloud
#admin/ppu908#m2

#/media/HDD/owncloudData/

#owncloud
#ppu908#m1
#owncloud


sudo systemctl enable apache2 mariadb
```





## VPN

```bash
curl -L https://install.pivpn.io | bash
```

sudo su -c "echo 1 > /proc/sys/net/ipv4/ip_forward"
sudo sysctl -w net.ipv4.ip_forward=1
sudo iptables -t nat -A POSTROUTING -s 10.6.0.0/24 -o eth0 -j MASQUERADE  # gitleaks:allow (PiVPN default subnet)


### In case of failure due to a Kernel update

```bash
sudo echo "1" > /boot/.firmware_revision # change the firmware hash to force it to be downloaded again
sudo rpi-update 
sudo reboot 
sudo apt-get install --reinstall wireguard-dkms
```








configure the firewall with input drop src 192.168.1.1




tmux








## insync


Use the article: [add-count-insync-portable-cli][insync]

[insync]: /p/add-count-insync-portable-cli/


```bash
wget https://procamora.github.io/downloads/insync/insync-armhf_1.3.17.36167_i386.tar.bz2 -O $HOME/Downloads/insync-armhf_i386.tar.bz2
tar -xjf $HOME/Downloads/insync-armhf_i386.tar.bz2 -C $HOME
cd $HOME/insync-portable
firefox https://insynchq.com/auth
./insync-portable add_account --auth-code 2/5ACzcYmorAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
./insync-portable start
./insync-portable manage_selective_sync pablojoserocamora@gmail.com
./insync-portable get_sync_progress
cd -
ln -s ~/pablojoserocamora@gmail.com/scripts/ ~
mkdir ~/decrypt_gdrive/
```



> If manage_selective gives a _curses.error: setupterm: could not find terminal_ error. Run the command:

    ```bash
    export TERM=xterm                                                  
    export TERMINFO=/etc/terminfo
    ```




## ftp

https://www.solvetic.com/tutoriales/article/3212-como-instalar-servidor-ftp-linux-centos7/




## unrar


To be able to decompress password-protected rar files we are going to download the non-free unrar package for arm:

```bash
wget https://procamora.github.io/downloads/unrar_5.2.7-0.1_armhf.deb
sudo dpkg -i unrar_5.2.7-0.1_armhf.deb
```

> **Important**: Do not install the package available in the repositories (unrar-free), it no longer works with password-protected rar files.






## motd


```bash
sudo rm /etc/motd
sudo rm /etc/update-motd.d/10-uname
#sudo sed -i -E 's/^#?PrintLastLog (yes|no)$/PrintLastLog no/' /etc/ssh/sshd_config
sudo wget https://raw.githubusercontent.com/gagle/raspberrypi-motd/master/motd.sh -O /etc/update-motd.d/10-stats
sudo chown root:root /etc/update-motd.d/10-stats
sudo chmod +x /etc/update-motd.d/10-stats
#sudo systemctl restart sshd
```




## My own programs


```bash
git config --global user.email "pablojoserocamora@gmail.com"
git config --global user.name "procamora"

# Minitrue
git clone git@github.com:procamora/minitrue $HOME/minitrue
sudo pip3 install -r $HOME/minitrue/requirements.txt
sudo apt install -y nmap texlive-latex-recommended texlive-latex-extra texlive-lang-english
chmod u+x $HOME/minitrue/bot_minitrue.py
chmod 644 $HOME/minitrue/mio_bot_minitrue.service
sudo cp $HOME/minitrue/mio_bot_minitrue.service /lib/systemd/system/



# Series Manager
git clone git@github.com:procamora/Gestor-Series $HOME/series_manager
pip3 install --user -r $HOME/series_manager/requirements_bot.txt
chmod u+x $HOME/series_manager/app/utils/bot_series.py
chmod 644 $HOME/series_manager/mio_bot_series_manager.service
sudo cp $HOME/series_manager/mio_bot_series_manager.service /lib/systemd/system/



# Bot Dicctionary
git clone git@github.com:procamora/bot_dictionary $HOME/bot_dictionary
pip3 install --user -r $HOME/bot_dictionary/requirements.txt
chmod u+x $HOME/bot_dictionary/bot_dictionary.py
chmod 644 $HOME/bot_dictionary/mio_bot_dictionary.service
sudo cp $HOME/bot_dictionary/mio_bot_dictionary.service /lib/systemd/system/



# Bot Common Ports
git clone git@github.com:procamora/bot_common_ports $HOME/bot_common_ports
pip3 install --user -r $HOME/bot_common_ports/requirements.txt
chmod u+x $HOME/bot_common_ports/bot_common_ports.py
chmod 644 $HOME/bot_common_ports/mio_bot_common_ports.service
sudo cp $HOME/bot_common_ports/mio_bot_common_ports.service /lib/systemd/system/



# Bot Promox
git clone git@github.com:procamora/bot_proxmox $HOME/bot_proxmox
pip3 install --user -r $HOME/bot_proxmox/requirements.txt
sudo apt install -y wakeonlan
chmod u+x $HOME/bot_proxmox/bot_proxmox.py
chmod 644 $HOME/bot_proxmox/mio_bot_proxmox.service
sudo cp $HOME/bot_proxmox/mio_bot_proxmox.service /lib/systemd/system/


# Personal wiki

pip3 install --user -r $HOME/wiki-personal/requirements.txt

# Manage systemd
sudo systemctl daemon-reload
sudo systemctl enable mio_bot_minitrue.service && sudo systemctl start mio_bot_minitrue.service
sudo systemctl enable mio_bot_series_manager.service && sudo systemctl start mio_bot_series_manager.service
sudo systemctl enable mio_bot_dictionary.service && sudo systemctl start mio_bot_dictionary.service
sudo systemctl enable mio_bot_common_ports.service && sudo systemctl start mio_bot_common_ports.service
sudo systemctl enable mio_bot_proxmox.service && sudo systemctl start mio_bot_proxmox.service

```




```bash
# pull all repos
DIRS=( minitrue series_manager bot_dictionary bot_common_ports bot_proxmox )
for dirs in "${DIRS[@]}"; do
    echo $HOME/$dirs
    git -C $HOME/$dirs pull && git -C $HOME/$dirs status
done
```




## BackupPC

```bash
wget -q -O - https://gist.githubusercontent.com/procamora/c32acb2f3ca4fb49c66e879644b11dc2/raw/76eb16ddaee21186e46a429ae9719723d960ab05/backuppc-ubuntu-installer.sh | sudo bash
sudo chmod 755 /etc/BackupPC
sudo htpasswd  /etc/BackupPC/BackupPC.users backuppc



sudo usermod -a -G hdd backuppc # careful, it may not exist yet
sudo usermod -a -G www-data backuppc

sudo chown backuppc:www-data /etc/BackupPC/
sudo chown backuppc:www-data /etc/BackupPC/BackupPC.users



firefox http://localhost/BackupPC_Admin
```


We are going to install the BackupPC service to back up the different hosts.



```bash
sudo apt install backuppc rsync

sudo htpasswd /etc/backuppc/htpasswd backuppc          # Set our own password


sudo systemctl enable backuppc
sudo systemctl stop backuppc
```


Since we are on a Raspberry Pi and we don't want to back up the machines onto a 32Gb Micro SD card, we are going to change the directory where backups are stored; to do this the first step will be to edit the configuration file and set the new directory:

```bash
sudo vim /etc/backuppc/config.pl

# Add

$Conf{TopDir} = '/media/HDD/backuppc';
$Conf{LogDir} = '/media/HDD/backuppc/log';
```



Once we have set the new directory, we copy all the directories and files that were in the default directory to the new one:


```bash
sudo cp -r /var/lib/backuppc/* /media/HDD/backuppc/
```


To avoid using the IPs we are going to set the name associated with each IP.

```bash
echo "# personal hosts
192.168.1.71        rp3
192.168.1.72        zero
192.168.1.141       xiaomi
192.168.1.144       4770k
" >> /etc/hosts
```
c




We set the necessary permissions for the directory. This step is linked to the Transmission one, since that is where the _hdd_ group is created.

```bash
sudo usermod -a -G hdd backuppc
sudo chown backuppc:backuppc /media/HDD/backuppc/ -R
```




To be able to use rsync on Linux without needing to enter passwords it is necessary to generate a passwordless SSH certificate (or use one that is already available, like the one I have for services). This certificate has to be in the backuppc directory, so it is necessary to log in as this user to generate/use the certificate.


> It may fail when copying the certificates if the SSH file does not have _permitRootLogin yes_ set.


```bash
sudo su - backuppc          # login user backuppc
ssh-copy-id root@4770k      # sends the id_rsa.pub certificate; if it's not called that, rename it
ssh-copy-id root@xiaomi
ssh-copy-id root@zero

# log in to the servers to add the fingerprint
/usr/bin/ssh -q -x -l root rp4
/usr/bin/ssh -q -x -l root xiaomi
/usr/bin/ssh -q -x -l root zero
```

Afterwards it would be necessary to log in to each machine so that its fingerprint gets registered and it is not asked for again.



Once this is done, the SSL configuration on the apache side would be as follows:

```bASH
sudo mkdir -p /etc/apache2/ssl/            # Create the directory where certificates are kept

# Send the certificates
scp procamora@4770k:/home/procamora/Documents/CA/server/backuppc.key /etc/apache2/ssl/
scp procamora@4770k:/home/procamora/Documents/CA/server/backuppc.cert /etc/apache2/ssl/

scp procamora@4770k:/home/procamora/Documents/CA/ca/cacert.cert /etc/apache2/ssl/

# Take the SSL template and modify it
sudo cp /etc/apache2/sites-available/default-ssl.conf /etc/apache2/sites-available/backuppc.conf
```


We edit the file we just created, adding the path to the certificates, the DocumentRoot and ServerName.

```bash
sudo vim /etc/apache2/sites-available/backuppc.conf
```


```bash
<IfModule mod_ssl.c>
        <VirtualHost _default_:443>
            ServerAdmin webmaster@localhost
            ServerName backuppc.procamora.com
            ServerAlias backuppc.procamora.com

            DocumentRoot /usr/share/backuppc/cgi-bin/

            # Available loglevels: trace8, ..., trace1, debug, info, notice, warn,
            #LogLevel info ssl:warn

            ErrorLog ${APACHE_LOG_DIR}/error.log
            CustomLog ${APACHE_LOG_DIR}/access.log combined

            #   SSL Engine Switch:
            #   Enable/Disable SSL for this virtual host.
            SSLEngine on
            SSLCertificateFile      /etc/apache2/ssl/backuppc.cert
            SSLCertificateKeyFile   /etc/apache2/ssl/backuppc.key

            #SSLCertificateChainFile /etc/apache2/ssl.crt/server-ca.crt
            #SSLCACertificatePath /etc/ssl/certs/
            SSLCACertificateFile /etc/apache2/ssl/cacert.cert
            #SSLCARevocationPath /etc/apache2/ssl.crl/
            #SSLCARevocationFile /etc/apache2/ssl.crl/ca-bundle.crl
            #SSLVerifyClient require
            #SSLVerifyDepth  10
            #SSLOptions +FakeBasicAuth +ExportCertData +StrictRequire
            <FilesMatch "\.(cgi|shtml|phtml|php)$">
                            SSLOptions +StdEnvVars
            </FilesMatch>
            <Directory /usr/lib/cgi-bin>
                            SSLOptions +StdEnvVars
            </Directory>
        </VirtualHost>
</IfModule>
```

Once the file is configured, what remains is to: enable the SSL module, enable the VirtualHost we created and restart the Apache configuration:

```bash
sudo a2enmod ssl
sudo a2ensite backuppc.conf
sudo systemctl reload apache2
```


Lastly, in order to be able to do local backups it is necessary for the backuppc user to be able to run the tar command as sudo without a password:

```bash
sudo echo "backuppc ALL=NOPASSWD: /bin/tar" > /etc/sudoers.d/backuppc
```


Once all this configuration is done, all that is left is to connect through the browser to the url: [http://192.168.1.71/backuppc/][backuppc1] or to
[https://backuppc.procamora.com][backuppc2].

[backuppc1]: http://192.168.1.71/backuppc/
[backuppc2]: https://backuppc.procamora.com


In the host section we will have to add all the hosts we want to back up, and in the xfer section we will set that the default protocol is rsync and the directories we want to back up. We can also exclude files such as (\*.iso, \*.class, \*.pyc, etc). Within each host we can override these rules by setting some more specific ones.


```
http://backuppc.sourceforge.net/faq/localhost.html
http://backuppc.sourceforge.net/faq/ssh.html
https://backuppc.procamora.com/backuppc/index.cgi?action=view&type=docs#_conf_xferloglevel_SSH
```


> Restore a file compressed by backuppc
> sudo perl -MCompress::Zlib -e 'undef $/; print uncompress(<>)' < /media/HDD/backuppc/pc/rp3/119/f%2fetc%2f/fbackuppc/fapache.conf


###################################################### d










sudo mkdir /lib/systemd/system/mio
sudo touch /lib/systemd/system/mio/client_ssh.service
sudo chmod 644 /lib/systemd/system/mio/client_ssh.service
