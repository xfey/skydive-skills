---
name: powertoys-crop-lock
title: "Choose a live or frozen Crop And Lock view"
description: "Separate a read-only live crop from an interactive crop or a still screenshot."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Crop And Lock", "Thumbnail", "Reparent"]
sources:
  - title: "Crop And Lock · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/crop-and-lock"
  - title: "CropAndLockProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/CropAndLockProperties.cs"
---

# Choose a live or frozen Crop And Lock view

Separate a read-only live crop from an interactive crop or a still screenshot.

1. Enable **PowerToys Settings > Crop And Lock**. Focus the source window, invoke a mode and drag a rectangle inside it. **Esc** cancels selection.

2. **Win+Ctrl+Shift+T** creates a **Thumbnail**. It follows changes while input stays with the source.

3. **Win+Ctrl+Shift+R** uses **Reparent**. The cropped window replaces the source and accepts input. Close it to restore the original window.

![Thumbnail — Live view → Reparent — Live input → Screenshot — Frozen frame](./assets/diagram.svg)

4. For **Screenshot**, use **Win+Ctrl+Shift+S** on builds with that mode. The selected pixels remain frozen when the source changes.

5. If Reparent loses tabs or stops responding, restore the window from maximized or full screen before cropping. Thumbnail handles more window types.
