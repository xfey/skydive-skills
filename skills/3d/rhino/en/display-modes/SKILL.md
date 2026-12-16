---
name: rhino-display-modes
title: "Viewport display modes and visibility controls"
description: "Switch between construction, material and illustration views and customize visible edges."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["SetDisplayMode", "Shaded", "Rendered", "Arctic", "Technical", "Monochrome", "Pen"]
sources:
  - title: "McNeel · Rhino 8 · View display mode options"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/options/view_displaymode_options.htm"
  - title: "McNeel · Rhino 8 · Arctic display mode options"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/options/view_displaymodes_arctic.htm"
  - title: "McNeel · Rhino 8 · Technical display mode options"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/options/view_displaymodes_technical.htm"
---

# Viewport display modes and visibility controls

Pick a display mode from the viewport title menu. **SetDisplayMode** (`_SetDisplayMode`) targets the active viewport or all viewports.

- Use ⌥⌘+W (Windows Ctrl+Alt+W) for **Wireframe** to see through surfaces. ⌥⌘+S (Windows Ctrl+Alt+S) switches to **Shaded** for opaque faces with layer colors.

- ⌥⌘+R (Windows Ctrl+Alt+R) previews materials in **Rendered**. **Raytraced** refines the rendering over time. **Arctic** uses white surfaces with soft contact shadows to reveal form.

![Viewport display modes and visibility controls · Wireframe / Shaded / Technical](./assets/controls.svg)

- **Technical** draws obscured features with dotted lines. **Pen** uses black strokes and paper texture. **Monochrome** combines grayscale shading with black silhouettes and edges.

- Under **View → Display Modes** in Settings (Windows **Tools → Options → View → Display Modes**), copy a mode and adjust isocurves, tangent seams, mesh wires or SubD creases in **Visibility**.
