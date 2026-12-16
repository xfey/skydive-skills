---
name: powertoys-palette-extensions
title: "Install Command Palette extensions and assign aliases"
description: "Expose an extension command by search alias or system-wide shortcut."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Command Palette extensions", "Extensions", "Aliases"]
sources:
  - title: "Command Palette extensions · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/command-palette/finding-and-installing-extensions"
  - title: "Command Palette settings · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/command-palette/settings"
---

# Install Command Palette extensions and assign aliases

Expose an extension command by search alias or system-wide shortcut.

1. Press **Win+Alt+Space** and select **Settings > Extensions > Gallery** in Command Palette. Filter by author, name or category.

2. Open the details and choose **Install**. The gallery displays WinGet progress for installation, updates and removal.

3. Under **Extensions > Installed**, expand the extension and enable it. Open its settings page when available to choose what it searches.

![Gallery — WinGet install → Alias — Inside palette → Hotkey — System-wide](./assets/diagram.svg)

4. Choose a command and give it a short alias for use inside the palette. Assign a global hotkey to invoke the command directly from other apps.

5. Press **Ctrl+E** in palette settings to find assigned shortcuts and aliases. Disable the extension under **Installed** to suspend its commands while retaining the installation.
