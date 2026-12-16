---
name: figma-popover-menu
title: "Manual overlay positioning and popover bounds"
description: "Align a popover to its trigger, preserve offsets on swaps and control the area that receives outside clicks."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [popover, manual position, submenu, overlay]
sources:
  - title: "Create overlays in your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360039818254-Create-overlays-in-your-prototypes"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Manual overlay positioning and popover bounds

**Manual** positions the overlay relative to its source frame. Its frame bounds determine which clicks count as outside.

- Size the overlay frame to its content. For variable-height content use **Shift+A** and **Hug contents**. Transparent padding still lies inside the clickable bounds. **Add auto layout** is also available in Quick Actions **Cmd+K** (Windows **Ctrl+K**).

- Open **Prototype** with **Shift+E**. Connect the trigger to the overlay and choose **Open overlay → Manual**. Drag the preview into position on the source frame.

- Align the corresponding edges and leave the desired gap. For a lower-right alignment, set the overlay’s right edge flush with the trigger and its top below the trigger’s bottom.

![Equal-width overlays retain a common right edge after a swap](./assets/popover-menu.svg)

- Use **Close when clicking outside** independently of **Add background behind overlay**. Disable the background to keep the source undimmed.

- **Swap overlay** keeps the original position and creates no history entry. For a return path connect **Swap overlay** back explicitly. **Back** targets the preceding screen.
