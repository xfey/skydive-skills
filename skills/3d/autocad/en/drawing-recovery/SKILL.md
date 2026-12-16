---
name: autocad-drawing-recovery
title: "Drawing audit and file recovery"
description: "Check an open database or recover a damaged drawing and its references."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Drawing Recovery", "AUDIT", "RECOVER", "RECOVERALL", "AUDITCTL"]
sources:
  - title: "AutoCAD · AUDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-62DDB935-61B1-49DA-8238-3EF1CC45259B.htm"
  - title: "AutoCAD · RECOVER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-78F5B1AB-583F-410F-85DA-6D03768832C8.htm"
  - title: "AutoCAD · RECOVERALL (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-3925BB47-5AB2-4BDB-A5D7-54CF8008B18C.htm"
  - title: "AutoCAD · Restore, Repair, and Recover Drawings"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-C62ED04D-3638-4EFE-ADA1-5677F7DE7835.htm"
  - title: "AutoCAD for Mac · RECOVER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-78F5B1AB-583F-410F-85DA-6D03768832C8.htm"
---

# Drawing audit and file recovery

`AUDIT` checks the current drawing database. At **Fix any errors detected?** choose **No** for a report or **Yes** to attempt corrections.

- Review errors found and fixed in command history. `AUDITCTL=1` writes a detailed `.adt` report of problems and actions.

- `AUDIT` puts problematic objects in the current space into the Previous set. Use `P` at a selection prompt to locate surviving objects.

![Open / AUDIT · File / RECOVER · Host + xrefs](./assets/controls.svg)

- `RECOVER` selects a damaged file, salvages readable data and opens the result. Use it when normal opening fails or Audit leaves errors.

- Windows `RECOVERALL` extends recovery to attached xrefs. Review the per-file results and save the recovered drawing under a distinct name before replacing any original.
