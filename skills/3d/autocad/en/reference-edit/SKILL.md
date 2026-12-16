---
name: autocad-reference-edit
title: "In-place editing and the reference working set"
description: "Edit against host geometry or open the source separately and reload it."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Working Set", "REFEDIT", "REFSET", "REFCLOSE", "XOPEN", "XREF"]
sources:
  - title: "AutoCAD · REFEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-2DF3CF4E-63AC-45DF-8E8E-E6912215EEFF.htm"
  - title: "AutoCAD · REFSET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B441D1B3-A1F6-49F7-A43F-B74DB39FAAA2.htm"
  - title: "AutoCAD · REFCLOSE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-F75E70EF-31EB-4F69-9FB9-9BBA1EC41EEF.htm"
  - title: "AutoCAD · XOPEN (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-6CD56F5F-AB89-482C-B1DC-57A95987ABED.htm"
  - title: "AutoCAD for Mac · REFEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-2DF3CF4E-63AC-45DF-8E8E-E6912215EEFF.htm"
---

# In-place editing and the reference working set

`REFEDIT` (Mac **Tools → Edit Xref In-place**) takes a block or DWG reference. Select the intended nested definition in **Reference Edit**.

- Choose all nested objects or prompt for a subset. Editable objects form the **working set**. Faded context remains available for visual alignment.

- `REFSET` → **Add** transfers a host object into the reference when saved. **Remove** can remove an object from the saved reference. These choices change membership.

![Host + reference · REFEDIT / working set · XOPEN / source](./assets/controls.svg)

- `REFCLOSE` → **Save** writes the definition back to the block or source DWG. **Discard** abandons the in-place changes. Other users of the source see saved edits after reload.

- `XOPEN` opens a drawing reference in a separate window. Choose a nested file if prompted, save the source, then **Reload** it from `XREF` in the host.
