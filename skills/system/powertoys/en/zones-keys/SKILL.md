---
name: powertoys-zones-keys
title: "Navigate FancyZones with Windows snap keys"
description: "Choose numeric or spatial movement, expand a window and cycle a stack."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["FancyZones", "Windows Snap", "Zone index"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/fancyzones"
---

# Navigate FancyZones with Windows snap keys

Choose numeric or spatial movement, expand a window and cycle a stack.

1. Enable **PowerToys Settings > FancyZones > Override Windows Snap**. Focus the window to move.

2. Under **Move windows based on**, choose **Zone index**. **Win+Left/Right** walks zone numbers. **Win+Up/Down** retains Windows behavior.

3. Choose **Relative position** to use **Win+Arrow** in all four directions. In this mode **Win+Ctrl+Alt+Arrow** expands into neighboring zones.

![Index — Win + ← / → → Position — All four arrows → Same zone — Win + PgUp / PgDn](./assets/diagram.svg)

4. Enable **Move windows between zones across all monitors** to continue beyond the current display. **Win+Shift+Left/Right** still sends a window to the next monitor.

5. Enable **Switch between windows in the current zone** and use **Win+PgUp** or **Win+PgDn** to bring another snapped window forward.
