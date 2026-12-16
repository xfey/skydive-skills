---
name: powertoys-zones-drag
title: "Snap and span zones with the mouse"
description: "Control when drop targets appear and how several zones become one window footprint."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["FancyZones", "Shift drag", "Zone span"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/fancyzones"
---

# Snap and span zones with the mouse

Control when drop targets appear and how several zones become one window footprint.

1. In **PowerToys Settings > FancyZones**, leave **Hold Shift key to activate zones while dragging** on. Drag a title bar and hold **Shift** until the destination lights up.

2. Enable **Use non-primary mouse button to toggle zone activation** to toggle the overlay with a right-click during a normal left drag.

3. With both activation options off, dragging shows zones automatically. Hover at a shared edge to highlight both neighbors. Adjust **Distance to highlight adjacent zones** in the layout editor.

![Reveal — Shift + drag → Extend — Hold Ctrl → Drop — Bounding box](./assets/diagram.svg)

4. Once the first zone lights up, keep dragging with **Ctrl** across additional zones. Enable the middle-button spanning option for a mouse toggle instead.

5. Release the drag over the selection. The window takes the smallest enclosing rectangle, including gaps in a nonrectangular selection.
