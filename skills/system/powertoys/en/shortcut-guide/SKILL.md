---
name: powertoys-shortcut-guide
title: "Search and pin app shortcuts in Shortcut Guide"
description: "Filter by foreground app and choose what holding the Windows key reveals."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Shortcut Guide", "Taskbar indicators", "Shortcut search"]
sources:
  - title: "Shortcut Guide · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/shortcut-guide"
---

# Search and pin app shortcuts in Shortcut Guide

Filter by foreground app and choose what holding the Windows key reveals.

1. Enable **PowerToys Settings > Shortcut Guide**. Focus the app and press **Win+Shift+?** using the slash key on a US keyboard.

2. Choose an app in the sidebar. The guide uses shortcut lists for recognized foreground and background apps. Pin a shortcut to keep it above its category.

3. Use **Ctrl+F** to search the selected page by name, key or modifier. **Esc** clears a query, then closes the guide on the next press.

![Open — Win + Shift + ? → Filter — Ctrl + F → Pin — Top of app list](./assets/diagram.svg)

4. In **Hold Windows key** choose taskbar indicators, the full guide or Off. The default 900 ms delay accepts 100–5000 ms.

5. Taskbar indicators disappear on release. For the full guide this is optional. **Exclude apps** accepts one foreground executable name per line.
