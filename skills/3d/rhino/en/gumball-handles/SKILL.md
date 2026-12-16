---
name: rhino-gumball-handles
title: "Gumball transforms, extrusion and cut handles"
description: "Read axis handles, duplicate during a drag and relocate the pivot independently."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Gumball", "GumballRelocate", "Extrude", "Cut", "Snappy Dragging"]
sources:
  - title: "McNeel · Rhino 8 · Gumball"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/gumball.htm"
---

# Gumball transforms, extrusion and cut handles

Turn on **Gumball** (`_Gumball`) in the status bar. Hover a handle for actions specific to the selected geometry.

- Drag an arrow to translate, a planar grip to move in two axes or an arc to rotate. Click an arrow or arc to type distance or degrees. Tap ⌥ Option (Windows Alt) during a drag to leave a copy.

- Drag a square for one-axis scaling. Shift with the square scales all three axes, Shift with a planar grip scales two. Click the square for a factor such as 0.5.

![Gumball transforms, extrusion and cut handles · Arrow · arc · square / Dot · cut line / Relocate](./assets/controls.svg)

- Drag the dot to extrude. Shift-drag it for both sides on a profile, or to extend a face with planar neighbors. On a closed planar profile, drag the cut line through a body to subtract. Hold ⌘ (Windows Ctrl) for **Boss** to add material, Shift for **BothSides**.

- Open the menu ball for **Relocate Gumball** (`_GumballRelocate`), pick origin and axes, or double-click a handle to edit the widget. **Snappy Dragging** uses Osnaps, **Smooth Dragging** ignores them.
