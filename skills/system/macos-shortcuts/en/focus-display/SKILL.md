---
name: macos-shortcuts-focus-display
title: "Set Focus, display, sound and Wi-Fi controls"
description: "Specify a target state, a duration or a toggle and restore numeric levels."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Set Focus", "Set Brightness", "Set Appearance", "Set Volume", "Set Wi-Fi"]
sources:
  - title: "What’s new in Shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/101583"
  - title: "Action connections · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/action-connections-apda850ab0e1/7.0/mac/26"
  - title: "Use variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-variables-apdd02c2780c/7.0/mac/26"
---

# Set Focus, display, sound and Wi-Fi controls

Specify a target state, a duration or a toggle and restore numeric levels.

1. Search for **Set Focus**, click the Focus name, select On and choose when it should end. **Get Current Focus** can supply a condition before switching.

2. Use **Set Appearance** for Light, Dark or a toggle. An explicit appearance produces the same result across repeated runs.

3. Search for **Set Brightness**, **Set Night Shift** or **Set True Tone**. The connected display and hardware determine which controls take effect.

![Set Focus — Until time · Set Brightness — 65% · Set Appearance — Light ↔ Dark](./assets/diagram.svg)

4. Before **Set Volume**, capture the current volume with **Get Device Details**. Use the saved token in a later volume action to restore that level.

5. For **Set Wi-Fi**, click the operation to choose Turn or Toggle. Place a network request before switching Wi-Fi off if it depends on that connection.
