---
name: macos-shortcuts-menu-bar-dock
title: "Menu bar, Dock wrappers and widgets"
description: "Choose a persistent launcher for a shortcut or an ordered collection."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Pin in Menu Bar", "Add to Dock", "Edit Shortcuts"]
sources:
  - title: "Run a shortcut from another app · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/launch-a-shortcut-from-another-app-apd163eb9f95/7.0/mac/26"
  - title: "Run a shortcut from the app · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/run-a-shortcut-from-the-app-apd5ba077760/7.0/mac/26"
  - title: "Run shortcuts from a widget · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/run-shortcuts-from-a-widget-apd029b36d05/7.0/mac/26"
---

# Menu bar, Dock wrappers and widgets

Choose a persistent launcher for a shortcut or an ordered collection.

1. In the editor open `Details > Pin in Menu Bar`. Click the Shortcuts icon in the menu bar and choose the shortcut. Clear the checkbox to unpin it.

2. Select a shortcut in the library and choose `File > Add to Dock`. macOS creates a launcher app in `~/Applications` and adds its icon to the Dock.

3. Click the wrapper to run its shortcut. For access without a separate icon, Control-click the Shortcuts app in the Dock and use **Run Shortcut**.

![Menu bar — Pin in Menu Bar · Dock — Add to Dock · Widget — Shortcut or folder](./assets/diagram.svg)

4. Click the date in the menu bar and choose `Edit Widgets > Shortcuts`. Control-click the placed widget and choose **Edit Shortcuts** to pick one shortcut or a folder.

5. Menu bar and Dock clicks supply no current app selection. For a folder widget, reorder its shortcuts in the library to change which ones appear.
