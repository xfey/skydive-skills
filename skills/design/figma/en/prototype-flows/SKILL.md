---
name: figma-prototype-flows
title: "Prototype flow starting points and keyboard triggers"
description: "Define separate entry frames, record Keyboard/Gamepad triggers and copy flow-specific links."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [flow starting point, prototype testing, Keyboard/Gamepad, presentation]
sources:
  - title: "Create and manage prototype flows"
    url: "https://help.figma.com/hc/en-us/articles/360039823894-Create-and-manage-prototype-flows"
  - title: "Prototype triggers"
    url: "https://help.figma.com/hc/en-us/articles/360040035834-Prototype-triggers"
  - title: "Play your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360040318013-Play-your-prototypes"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Prototype flow starting points and keyboard triggers

Multiple flows can share destinations. Each top-level frame can have one flow starting point.

- To turn loose layers into a starting frame, select them on the canvas and run Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Frame selection**. Press **Shift+E**. Select a top-level frame and click **Flow starting point → +**. Figma may add a starting point automatically when the first connection is created.

- Double-click the blue flow label to rename it. Use **Edit description** for instructions. Drag the start icon to move the entry to another frame.

- For a keyboard path add an interaction, choose **Keyboard/Gamepad** and press a key or combination. Set the action and destination independently of click triggers.

![Distinct starting points can lead to a shared destination](./assets/prototype-flows.svg)

- Click the blue icon for inline preview. In **Present**, **R** restarts the current flow when Figma shortcuts are enabled. **Show hints on click** controls hotspot hints.

- Hover next to **Flow starting point** and click **Copy link** to link to that entry. Deselect all layers to view every starting point under **Flows**.
