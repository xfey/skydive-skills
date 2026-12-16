---
name: autocad-trace-markup
title: "Trace markup and drawing edit modes"
description: "Switch the editable target between a feedback overlay and its host drawing."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Trace", "TRACE", "TRACEFRONT", "TRACEBACK"]
sources:
  - title: "AutoCAD · TRACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D5D7D88B-6C2F-46F9-84F0-FD7B438BDCED.htm"
  - title: "AutoCAD · TRACEFRONT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-BA5EED80-4DBB-478E-802B-B1BA933E3FA1.htm"
  - title: "AutoCAD · TRACEBACK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-8B2037E1-D1E3-496F-BF67-ACBC4155AE89.htm"
  - title: "AutoCAD for Mac · TRACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-D5D7D88B-6C2F-46F9-84F0-FD7B438BDCED.htm"
---

# Trace markup and drawing edit modes

`TRACE` → **New** creates a markup surface in desktop AutoCAD for Windows or Mac. **Open** activates an existing trace from the drawing.

- `TRACEFRONT` switches to trace editing. The host dims. Draw marks on the active trace while the underlying DWG geometry stays unchanged.

- `TRACEBACK` switches to viewing the trace. The markup dims and the drawing becomes editable. Use this mode to apply a proposed revision to actual geometry.

![Front / mark up · Back / edit DWG · Close / host](./assets/controls.svg)

- `TRACE` → **Remove Contribution** removes your objects from the active trace. **Delete** targets an entire trace. Use **Rename** to distinguish reviews.

- **Close** leaves the active trace. Reopen it from the Trace palette to revisit feedback separately from host edits.
