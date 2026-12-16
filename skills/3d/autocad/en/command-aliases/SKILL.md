---
name: autocad-command-aliases
title: "Workspaces, palettes and PGP aliases"
description: "Map command entry and palette shortcuts across platforms and reload personal aliases."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Command Aliases", "WORKSPACE", "ALIASEDIT", "WBLOCK", "REINIT", "CUI", "PGP"]
sources:
  - title: "AutoCAD · WORKSPACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-8B5DFCAD-7CE6-4C57-9CA3-5243E54D5EB1.htm"
  - title: "AutoCAD · ALIASEDIT (Express Tool)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-34DAD04D-7CA2-43B6-9287-885E61B7C918.htm"
  - title: "AutoCAD · To Manage Command Aliases"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Customization/files/GUID-D4CACED6-DFBA-43C3-BC42-8D980AB3AE75.htm"
  - title: "Autodesk · AutoCAD shortcut guide (简体中文)"
    url: "https://www.autodesk.com.cn/shortcuts/autocad"
  - title: "AutoCAD for Mac · Parts of the User Interface"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-625D0F08-A320-48A1-9E36-01F06CF51502.htm"
---

# Workspaces, palettes and PGP aliases

Windows **Workspace Switching → Drafting & Annotation** restores the 2D ribbon. Choose **3D Modeling** for solid tools. `WORKSPACE` → **Save As** records the arrangement.

- Mac **⌘1** toggles Tool Sets, **⌘3** Command Line and **⌘5** Properties Inspector. Windows uses **Ctrl+9** for the command line and **Ctrl+1** for Properties.

- Type an alias at the idle prompt and press **Enter**. Inside a command the same letters can select options. `W` starts `WBLOCK` but means **Window** at Select objects.

![Idle prompt / W > WBLOCK · Select objects / W > Window](./assets/controls.svg)

- Windows **Manage → Customization → Edit Aliases → Edit Aliases** opens `acad.pgp`. Append `RV, *REVCLOUD` under user aliases. The last definition wins.

- Run `REINIT` and check **PGP File**, or use Express Tools `ALIASEDIT`. Aliases start commands. Assign key combinations separately in `CUI`.

- Mac **Tools → Customize → Edit Command Aliases (PGP)** runs `ALIASEDIT`. **Apply** saves changes to `acaduser.pgp`. **Reveal in Finder** locates it.
