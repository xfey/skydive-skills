---
name: gimp-dock-layout
title: "Dock tabs and recover tool options"
description: "Rebuild a missing panel or divide a dock into persistent groups."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Tool Options", "Docks", "Single-Window Mode", "Recently Closed Docks", "Workspace"]
sources:
  - title: "GIMP 3.0 — Dialogs and Docking"
    url: "https://docs.gimp.org/3.0/en/gimp-concepts-docks.html"
  - title: "GIMP 3.0 — The “Windows” Menu"
    url: "https://docs.gimp.org/3.0/en/gimp-windows.html"
---

# Dock tabs and recover tool options

A tab shares space with its neighbors. A dock separator creates a second visible pane.

`Windows > Dockable Dialogs > Tool Options`

1. Double-clicking a tool icon also brings up its options. Switch tools to see the controls follow.
2. Drag the tab itself onto another tab strip to group dialogs. Dragging a control inside the panel changes its value.
3. Drop on the highlighted edge between groups to split the dock. Drag the divider to allocate height.

![Tool options · Shared tabs · Split dock](./assets/diagram.svg)

4. Use `Windows > Recently Closed Docks` to recover a closed group with its tabs together.
5. Toggle **Tab** over the canvas to hide or reveal docks. `Windows > Single-Window Mode` joins the workspace into one window.
