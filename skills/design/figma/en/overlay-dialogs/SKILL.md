---
name: figma-overlay-dialogs
title: "Open overlay, Swap overlay and Close overlay"
description: "Control overlay transitions, backdrop opacity and dismissal without replacing the underlying frame."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [modal, drawer, overlay, swap overlay]
sources:
  - title: "Create overlays in your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360039818254-Create-overlays-in-your-prototypes"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Prototype animations"
    url: "https://help.figma.com/hc/en-us/articles/360040522373-Prototype-animations"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Open overlay, Swap overlay and Close overlay

**Open overlay** displays a destination frame above the current screen. **Swap overlay** replaces the active overlay in place.

- For loose layers, create the destination with Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Frame selection**. In **Prototype** (**Shift+E**), connect the trigger layer to a separate frame. Select **On click → Open overlay**, then choose the destination and position.

- **Animation** controls transition, direction, easing and duration. Center a modal with **Dissolve** or align a drawer to an edge with **Move in** directed inward.

- **Add background behind overlay** sets the backdrop color and opacity. Enable **Close when clicking outside** for outside dismissal. Bind **Close overlay** to an explicit close control.

![Swap overlay retains the position and backdrop while replacing the foreground](./assets/overlay-dialogs.svg)

- For **Swap overlay**, connect a trigger inside the current overlay to the replacement frame. Set a new transition if needed. The replacement inherits the original position.

- In **Prototype**, click the blue overlay icon to edit shared settings. The overlay owns these settings across incoming connections.
