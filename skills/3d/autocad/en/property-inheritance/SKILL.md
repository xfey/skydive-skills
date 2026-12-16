---
name: autocad-property-inheritance
title: "ByLayer, ByBlock and Match Properties"
description: "Remove explicit overrides or copy a controlled subset of object properties."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Match Properties", "SETBYLAYER", "MA", "MATCHPROP", "ByLayer", "ByBlock"]
sources:
  - title: "AutoCAD · SETBYLAYER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-A9D9FF14-4EF6-4A25-B0F4-506C6B792E9E.htm"
  - title: "AutoCAD · MATCHPROP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-BD476C7C-2CA4-4FB2-8A9E-EAAD5A072445.htm"
  - title: "AutoCAD · Block Object Properties Reference"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-25E9F20C-D146-426C-8815-37DF48D2D33F.htm"
  - title: "AutoCAD · The Properties Palette"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-94C065AB-FF9E-4752-B778-23D2FBB87E18.htm"
  - title: "AutoCAD for Mac · MATCHPROP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-BD476C7C-2CA4-4FB2-8A9E-EAAD5A072445.htm"
---

# ByLayer, ByBlock and Match Properties

Open **Properties** (**Ctrl+1** Windows, **⌘5** Mac Inspector). Inspect color, linetype and lineweight separately. A selection can mix inherited and explicit properties.

- **ByLayer** follows the owning layer. An explicit color remains fixed through layer color changes. **ByBlock** inside a block follows its reference’s corresponding property.

- Windows `SETBYLAYER` → **Settings** limits which overrides are cleared. Select unlocked objects, then decide whether to convert ByBlock properties too.

![ByLayer / layer color · ByBlock / reference · Explicit / fixed](./assets/controls.svg)

- **Include blocks** can change shared definitions, affecting other insertions. Leave it off to preserve intentional internal overrides.

- `MATCHPROP` (`MA`, Mac **Modify → Match Properties**) takes the source first. Enter `S` for **Settings** before picking destinations.

- Clear **Layer** to keep destinations on their own layers. Matching ByLayer color copies the inheritance rule, so displayed colors can still differ.
