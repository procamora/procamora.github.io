---
title: Flashing the Nexus 9
description: We are going to explain how to flash the Nexus 9 LTE with different ROMs using adb sideload. This process is much simpler and faster than the ones used in the past. It can be done on any device. This procedure has been tested with the LineageOS and SlimRoms ROMs.
date: 2019-10-03
image: "/covers/android.png"
slug: "flashear-nexus-9"
tags:
  - nexus9
  - lineageos
  - slimroms
  - twrp
  - adb
  - sideload
categories:
  - Android
---


We are going to explain how to flash the Nexus 9 LTE with different ROMs using `adb sideload`. This process is much simpler and faster than the ones used in the past. It can be done on any device.

This procedure has been tested with the LineageOS and SlimRoms ROMs.









# Basic requirements

1. Have `adb` and `fastboot` installed.
1. Have USB debugging enabled on the device.

> Check that your user is allowed to run `adb`. If not, run it as root.








# Unlock the bootloader


1. If OEM lock is enabled, disable it in the developer options.
1. Reboot the device into fastboot mode:

	```bash
	adb reboot bootloader
	```

	> It can also be done by holding the **Volume Down** and **Power** keys with the device off until the boot manager appears. Then select _FASTBOOT_ and press **Power**.

1. Check that the device is in _FASTBOOT_ mode with:

	```bash
	fastboot devices
	```

	```
	HT51EWV00595    fastboot
	```

1. If the device is OEM locked, unlock it with:

	```bash
	fastboot oem unlock
	```

	```
	(bootloader) ability is 1
	(bootloader) Device stete is unlock already
	OKAY [  0.142s]
	Finished. Total time: 0.142s
	```

	> This command will reboot the device automatically.








# Install a custom recovery with fastboot

1. Download a custom recovery, for example [TWRP][twrp]. It will have a name similar to _twrp-x.x.x-x-flounder.img_.

	> Important: download the recovery for the device you are going to use; you can look for it at https://twrp.me/Devices/

1. Reboot the device into _FASTBOOT_ mode; the device has to be on for this. This step can be skipped if OEM was already unlocked, since the device will not have rebooted and will still be in _FASTBOOT_ mode.

	```bash
	adb reboot bootloader
	```

1. Check that the device is in _FASTBOOT_ mode with:

	```bash
	fastboot devices
	```

	```
	HT51EWV00595    fastboot
	```

1. Flash the device with the image downloaded before:


	```bash
	fastboot flash recovery <recovery_filename>.img
	```


	```
	Sending 'recovery' (13254 KB)                      OKAY [  0.761s]
	Writing 'recovery'                                 (bootloader) Device State : Unlocked
	OKAY [  1.034s]
	Finished. Total time: 1.800s
	```


1. Reboot the device into recovery mode. This can be done by hand with the _Volume_ and _Power_ keys, or with the command:

	```bash
	fastboot boot <recovery_filename>.img
	```

	```
	Downloading 'boot.img'                             OKAY [  0.740s]
	booting                                            OKAY [  0.174s]
	Finished. Total time: 0.919s
	```



# Install a ROM from the recovery

1. Download the ROM you want; in my case it was [SlimRoms][slimroms_nexus9].

1. Download the Google Apps, available at [OpenGApps][gapps]. For the Nexus 9 select ARM64 as the platform. The *nano* package is enough.

1. Once we have downloaded the files we are going to use, we need to be in Recovery mode with TWRP.

1. Go to the **Wipe** menu
   - Select **Format Data** and type _yes_. This removes the disk encryption and wipes the data in the internal storage.
   - Go back to the **Wipe** menu and select **Advanced Wipe**. Here select _Cache_ and _System_ to wipe these partitions


1. Finally we only have to install the ROM and the GApps. To do this go to **Advanced** and then to **ADB Sideload**, and swipe to start the sideload; it has to be started again after each install.
	- Install the ROM
	- Install the GApps

	```bash
	adb sideload rom.zip
	adb sideload gapps.zip
	```



1. **IMPORTANT:** [Install FED-Patcher v7 (ForceEncrypt Disable Patcher)][FED], only on the Nexus 9, so that the disk is not encrypted, since encryption lowers performance quite noticeably. It can be downloaded from the xda forum, where its author published it, or from [here][fedv7].


	```bash
	adb sideload fed_patcher_v7-signed.zip
	```



1. Once everything needed is installed, reboot the device and wait for it to boot normally; it can take more than 10 minutes.

	```bash
	adb reboot
	```


The source used for this guide was: [0][Fuente0]

[twrp]: https://dl.twrp.me/flounder/

[slimroms_nexus9]: https://slimroms.org/#/device/flounder_lte
[gapps]: https://opengapps.org/?api=7.1&variant=nano
[FED]: https://forum.xda-developers.com/nexus-9/development/fix-fed-patcher-forceencrypt-disable-t3200168
[fedv7]: /descargas/fed_patcher_v7-signed.zip

[Fuente0]: https://wiki.lineageos.org/devices/flounder_lte/install
