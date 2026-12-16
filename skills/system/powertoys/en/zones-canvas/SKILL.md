---
name: powertoys-zones-canvas
title: "Position overlapping FancyZones canvas regions"
description: "Place independent rectangles and fine-tune their edges in pixels."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["FancyZones", "Canvas", "Overlap"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/fancyzones"
---

# Position overlapping FancyZones canvas regions

Place independent rectangles and fine-tune their edges in pixels.

1. Press `` Win+Shift+` `` and choose **Create new layout > Canvas**. The editor starts with a single free-standing zone.

2. Add zones and drag them by their interiors. Resize a rectangle from its edges. Changes leave neighboring rectangles in place.

3. Use **Ctrl+Tab** to switch between the dialog and canvas. Arrows move the selected zone 10 px per press. **Ctrl+Arrow** moves it 1 px.

![Canvas — Free overlap → Move — 10 px / 1 px → Resize — ±5 px per edge](./assets/diagram.svg)

4. Use **Shift+Arrow** for a 10 px size step, 5 px on each edge. **Ctrl+Shift+Arrow** changes each edge by just 1 px.

5. Save and select the layout. In **PowerToys Settings > FancyZones > When multiple zones overlap**, choose how a drop in the shared area resolves.
