---
name: raycast-hyper-key
title: "Turn Caps Lock into a Hyper Key"
description: "Choose the modifier combination, single-tap behavior and command that each chord runs."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Hyper Key", "Caps Lock", "Include Shift", "Quick Press"]
sources:
  - title: "Hyper Key · Raycast Manual"
    url: "https://manual.raycast.com/hyper-key"
  - title: "Command Aliases & Hotkeys · Raycast Manual"
    url: "https://manual.raycast.com/command-aliases-and-hotkeys"
---

# Turn Caps Lock into a Hyper Key

Choose the modifier combination, single-tap behavior and command that each chord runs.

1. Press `⌘,` in Raycast and open **Keyboard → Hyper Key**. Choose **Caps Lock** as the physical key.

2. On Mac, holding Hyper sends `⌃⌥⌘`. Turn on **Include Shift** for `⌃⌥⇧⌘`. Raycast represents Hyper with `✦`.

3. Set **Quick Press** to **Trigger Escape**, **Does Nothing**, or **Trigger** to retain normal Caps Lock on a tap.

![Caps Lock → Hold for ⌃⌥⌘ · Include Shift → Hold for ⌃⌥⇧⌘ · Quick Press → Tap once for Escape](./assets/diagram.svg)

4. Select **Left Half** in Root Search. Press `⌘K`, choose **Configure Command → Set Hotkey**, then hold Caps Lock and tap `H` to record `✦H`.

5. If Caps Lock fails, click the green dot in **Settings → Keyboard** for **Hyper Key Diagnostic**. Check macOS **Modifier Keys** still maps Caps Lock to itself.

6. **Secure Input Compatibility** keeps Raycast bindings active during Secure Input and reserves the right Control key.
