---
title: Change the guake monitor
description: When you have several monitors, guake starts on the left-hand monitor by default; to put it on the right one you have to edit the guake executable
date: 2016-01-09
lastmod: 2016-01-09
slug: 2016_01_09_cambiar-monitor-guake
image: "/covers/software.png"
tags:
  - guake
categories:
  - Software
---



When you have several monitors, guake starts on the left-hand monitor by default; to put it on the right one you have to edit the guake executable

`vim /usr/bin/guake`


Look for the function ***get_final_window_rect*** and replace it with this:


```python
    def get_final_window_rect(self):
        """Gets the final size of the main window of guake. The height
        is the window_height property, width is window_width and the
        horizontal alignment is given by window_alignment.
        """
        screen = self.window.get_screen()
        height = self.client.get_int(KEY('/general/window_height'))
        width = 100
        halignment = self.client.get_int(KEY('/general/window_halignment'))

        # future we might create a field to select which monitor you
        # wanna use
        #monitor = 0 # use the left most monitor
        monitor = screen.get_n_monitors() - 1 # use the right most monitor

        monitor_rect = screen.get_monitor_geometry(monitor)
        window_rect = monitor_rect.copy()
        window_rect.height = window_rect.height * height / 100
        window_rect.width = window_rect.width * width / 100

        if width < monitor_rect.width:
            if halignment == ALIGN_CENTER:
                window_rect.x = monitor_rect.x + (monitor_rect.width - window_rect.width) / 2
            elif halignment == ALIGN_LEFT:
                window_rect.x = monitor_rect.x
            elif halignment == ALIGN_RIGHT:
                window_rect.x = monitor_rect.x + monitor_rect.width - window_rect.width

        window_rect.y = monitor_rect.y
        return window_rect
```

Sources: [0][0]

[0]: http://www.marcogiordanotd.com/blog/ubuntu/fix-guake-terminal-position-multi-monitor
