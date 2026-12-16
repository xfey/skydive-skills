---
name: photoshop-remove-distractions
title: "Remove Tool modes and Find Distractions"
description: "Choose how the Remove Tool fills pixels, refine detected areas and isolate corrections on masked layers."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Remove Tool, Find Distractions, cables, people]
sources:
  - title: "Remove wires, people, and distractions in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/remove-objects-fill-space/remove-wires-people-distractions.html"
  - title: "Remove objects from images in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/remove-objects-fill-space/remove-unwanted-objects-and-distractions.html"
  - title: "AI Remove Distractions in Photoshop, auto remove people and power lines - PhotoshopCAFE"
    url: "https://photoshopcafe.com/ai-remove-distractions-in-photoshop-auto-remove-people-and-power-lines/"
---

# Remove Tool modes and Find Distractions

In the options bar, **Mode > Auto** may use generative AI. **Generative AI is on** forces generation and **Generative AI is off** excludes it.

1. Choose **Remove Tool** from the **J** group. Add a blank layer with **Shift+Cmd+N** (Windows **Shift+Ctrl+N**) and enable **Sample All Layers** to read all visible layers while writing to the active layer.
2. Choose **Find distractions > Wires and cables** in the options bar. Removal runs immediately. Add a white layer mask and paint black to restore any lines removed by mistake.

![Distraction passes · Cables and people, Cables removed, Subject retained](./assets/diagram.svg)

3. On a separate layer choose **Find distractions > People** or **General distractions** where available. Use **+** to include missed areas and **−** to protect details in the overlay.
4. Click the check mark. For remaining pieces turn off **Remove after each stroke**, brush all pieces of one object, then commit together to keep them from sampling each other.

![Repair layers · People, Wires and cables, Original](./assets/settings.svg)
