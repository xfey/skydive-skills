---
name: autocad-xref-paths
title: "Xref attachments, overlays and saved paths"
description: "Control nested DWG propagation and repair links after moving a drawing tree."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Relative Path", "XREF", "XR", "XA", "XATTACH", "Overlay"]
sources:
  - title: "AutoCAD · XREF (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-7DD70C3C-B8AD-40F1-8A69-5D1EECEAB013.htm"
  - title: "AutoCAD · XATTACH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-BFD18916-9DFE-4FFF-8C98-4AE38A50A7F3.htm"
  - title: "AutoCAD · About Nesting and Overlaying Referenced Drawings"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0D7D1315-B58A-4BCD-9953-282FF578B144.htm"
  - title: "AutoCAD · About Setting Paths to Referenced Drawings"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-164C2548-91E6-476D-AFDF-6257340C2EE2.htm"
  - title: "AutoCAD for Mac · Set Paths to Referenced Drawings"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-5188114A-E5C3-49B0-B93B-08D15C7F8C1C.htm"
---

# Xref attachments, overlays and saved paths

`XREF` (`XR`) opens **External References** (Mac **⌘7**, References Manager). Choose **Attach DWG** or `XATTACH` (`XA`). Set insertion point, scale and rotation.

- If B attaches A and C references B, A travels into C. If B uses **Overlay** for A, A appears in B and stops there. Use the tree view to inspect nesting.

- **Relative Path** stores a route from the host folder. Move both files with that relationship intact. **Full Path** records the complete drive or network location.

![Attach / C sees A · Overlay / A stops at B](./assets/controls.svg)

- **No Path** stores a filename. Keeping both files in the same folder avoids search ambiguity. For a missing nested file, repair the path in its immediate parent.

- Compare **Saved Path** and **Found At**. Browse to the actual file, update the saved path and **Reload**. **Unload** preserves the link. **Detach** removes it.
