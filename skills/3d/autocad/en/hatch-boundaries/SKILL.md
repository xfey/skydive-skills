---
name: autocad-hatch-boundaries
title: "Hatch boundaries, islands and gap tolerance"
description: "Resolve nested loops, bridge small gaps and rebuild an associative boundary."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Island Detection", "HATCH", "H", "HE", "HPGAPTOL", "HATCHEDIT", "HPASSOC"]
sources:
  - title: "AutoCAD · HATCH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-27C104F2-B687-4025-B50B-A58E37329832.htm"
  - title: "AutoCAD · Hatch Creation Ribbon Contextual Tab"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-CF9C88AB-CD49-44A4-8A85-C26F60B828DA.htm"
  - title: "AutoCAD · HPGAPTOL (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E58FDE75-CDB6-4625-83A8-D0BA4CF6A96A.htm"
  - title: "AutoCAD · HATCHEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-2424838A-4B9D-4577-84E7-AE7949DA31AF.htm"
  - title: "AutoCAD for Mac · HATCH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1842ECE0-F4C5-4AFE-9B33-0C9E04CD5DFA.htm"
---

# Hatch boundaries, islands and gap tolerance

`HATCH` (`H`) opens **Hatch Creation** on Windows (Mac **Draw → Hatch**, Hatch visor or dialog). **Pick Points** searches around an interior click.

- **Select** uses the objects you pick. Include inner loops explicitly. **Associative** (`HPASSOC=1`) links new hatches to boundary edits.

- **Island Detection → Normal** alternates filled and empty at each loop. **Outer** stops at the first island. **Ignore** fills across all inner loops.

![Normal · Outer · Ignore](./assets/controls.svg)

- **Gap Tolerance** (`HPGAPTOL`) ignores gaps up to the entered drawing distance. Zero requires closure. A positive tolerance leaves the actual endpoints apart.

- `HATCHEDIT` (`HE`) → **Recreate Boundary** builds a polyline or region from a surviving hatch. Answer **Yes** to associate it with the new boundary.
