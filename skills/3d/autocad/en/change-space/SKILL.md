---
name: autocad-change-space
title: "CHSPACE transfers through a viewport"
description: "Move selected geometry between spaces while preserving its plotted position and size."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Change Space", "CHSPACE", "PS", "MSPACE", "PSPACE"]
sources:
  - title: "AutoCAD · CHSPACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-343F7917-6CED-4823-8E38-90895FF740EB.htm"
  - title: "AutoCAD · MSPACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-4FFCC0F6-ACA4-4C14-90BA-15A04E5ECA80.htm"
  - title: "AutoCAD · PSPACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-38E17265-2CF0-4A9F-8DF5-BC6A317C3683.htm"
  - title: "AutoCAD for Mac · CHSPACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-F231A958-B4EF-4B75-9AF6-887DE828106F.htm"
---

# CHSPACE transfers through a viewport

`CHSPACE` works on a layout in both desktop editions. Choose the starting space before selecting objects. The chosen viewport provides the coordinate and scale transform.

- For paper to model, run `PSPACE` (`PS`), start `CHSPACE`, select paper objects and press **Enter**. Activate the **Target** viewport if prompted and confirm.

- For model to paper, double-click inside the **Source** viewport, run `CHSPACE`, select visible model objects and confirm the source.

![Paper / 5 · Viewport / 1:50 · Model / 250](./assets/controls.svg)

- With matching units and a 1:50 view, 5 paper units become 250 model units. The opposite transfer divides by 50. A twisted view also changes orientation.

- The command moves the originals. Transferred model objects can appear through other viewports. Paper objects belong to just their layout.
