---
name: autocad-viewport-scale
title: "Viewport scale and display locking"
description: "Set an exact paper-to-model ratio, center the view and prevent accidental zoom changes."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Display Locked", "MVIEW", "PS", "CANNOSCALE", "ZOOM", "PSPACE"]
sources:
  - title: "AutoCAD · MVIEW (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-731B2752-B9E2-443E-816A-9B4851296455.htm"
  - title: "AutoCAD · To Lock the Scale of a Layout Viewport"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-F9A37755-68A8-489D-B508-253EDD88F356.htm"
  - title: "AutoCAD · Have You Tried: Pre-scale Layout Viewports"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-645754CB-7CF4-418F-8FA3-43E54AACD692.htm"
  - title: "AutoCAD · CANNOSCALE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C7111BEE-76AA-481D-AC51-8600A31FA23A.htm"
  - title: "AutoCAD for Mac · MVIEW (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-75E08254-011D-47BE-8A2F-AFF27248436B.htm"
---

# Viewport scale and display locking

In paper space select the viewport border. Open Properties (**⌘5** Mac, **Ctrl+1** Windows). Set **Display Locked** to No while composing the view.

- Choose **Standard scale** or enter **Custom scale** as paper units divided by model units. With mm in both spaces, 1:50 means 0.02.

- For a metre model on mm paper at 1:50 the factor is 1000/50 = 20. A unit conversion belongs in the viewport factor, leaving model geometry full size.

![1:100 / 0.01 · 1:50 / 0.02 · Lock view](./assets/controls.svg)

- Inside an unlocked viewport `ZOOM` → `1/50XP` sets 1:50 for matching units. Pan to center without rolling the wheel. Match annotation scale for annotative content.

- `PSPACE` (`PS`) → select border → **Display Locked → Yes** or use the status bar padlock. Zoom then affects the layout. Paper-space grips still resize the frame.
