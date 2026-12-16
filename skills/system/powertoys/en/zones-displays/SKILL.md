---
name: powertoys-zones-displays
title: "Assign FancyZones layouts to displays and desktops"
description: "Set a layout per work area and switch custom layouts while dragging."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["FancyZones", "Virtual desktops", "Quick layout switch"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/fancyzones"
  - title: "AppliedLayouts.cpp · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/fancyzones/FancyZonesLib/FancyZonesData/AppliedLayouts.cpp"
---

# Assign FancyZones layouts to displays and desktops

Set a layout per work area and switch custom layouts while dragging.

1. Switch desktops with **Win+Ctrl+Left/Right**. Press `` Win+Shift+` ``, select a monitor and click a layout to apply it. Double-click to apply and close.

2. Repeat on each desktop and monitor. Set horizontal and vertical defaults in the editor for newly connected displays.

3. In **PowerToys Settings > FancyZones**, showing zones on all monitors reveals separate targets. **Allow zones to span across monitors** creates one surface and requires identical DPI scaling.

![Desktop — Win + Ctrl + → → Display — Select layout → Quick switch — Win+Ctrl+Alt+1](./assets/diagram.svg)

4. Enable **Quick layout switch**, edit a custom layout and assign a digit. **Win+Ctrl+Alt+digit** applies it to the active display, even mid-drag.

5. With wheel switching enabled, scroll while targets are visible. Two or more numbered layouts cycle in key order, otherwise the wheel uses all custom layouts in editor order.
