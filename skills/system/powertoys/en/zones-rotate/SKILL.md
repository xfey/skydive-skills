---
name: powertoys-zones-rotate
title: "Rotate open windows across monitors with FancyZones"
description: "Preview moving groups of windows one screen over and distinguish single-window movement."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["FancyZones", "Rotate windows", "Monitor rotation"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/fancyzones"
---

# Rotate open windows across monitors with FancyZones

Preview moving groups of windows one screen over and distinguish single-window movement.

1. In **PowerToys Settings > FancyZones** enable **Rotate windows across monitors**. This action requires multiple displays.

2. Hold the **Rotation mode shortcut**, initially **Alt+X**. Keep the combination held while choosing the direction.

3. Press **Left** or **Right** to preview how the open windows will rotate by one monitor in that direction.

![Enter mode — Hold Alt + X → Preview — Left or right → Commit — Release keys](./assets/diagram.svg)

4. Release the mode shortcut after reviewing the destination screens. The windows change monitors together.

5. To send only the focused window across displays press **Win+Shift+Left/Right**. This remains a Windows shortcut even when FancyZones overrides snap arrows.
