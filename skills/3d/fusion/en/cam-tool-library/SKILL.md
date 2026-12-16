---
name: fusion-cam-tool-library
title: "Tool Library geometry, holders and cutting data"
description: "Separate cutter dimensions from assembly reach and store multiple feed and speed presets."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Tool Library", "Holder", "Cutting data"]
sources:
  - title: "Autodesk Fusion · Tool Library"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-TOOL-LIBRARY-OVERVIEW.htm"
  - title: "Autodesk Fusion · Work with tool libraries"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-TOOL-LIBRARY-SELECTION.htm"
  - title: "Autodesk Fusion · Work with tools"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/MFG-WORK-WITH-LIB-TOOLS.htm"
  - title: "Autodesk Fusion · Milling or Hole Making tool reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUID-A0197982-0082-45AF-B848-8D62CAF57C49.htm"
---

# Tool Library geometry, holders and cutting data

Open **Manufacture → Manage → Tool Library**. **Documents** contains tools in open files. **Local** and **Cloud** hold reusable libraries.

- Filter the **Fusion Library** by tool type and diameter. Copy a tool into a writable library or choose **New Tool** to define a cutter.

- Set diameter, flute count, corner radius and flute length. **Length below holder** measures projection from the holder, which may exceed the cutting length.

![Dimensions of a tool assembly](./assets/controls.svg)

- Define **Shaft** segments and choose a **Holder** to include their envelopes in collision checks. The shank and holder can approach walls even when the cutter clears.

- Save **Cutting data** per application. For milling, feed in mm/min equals rpm × flute count × mm per tooth. **Post processor** sets tool number and offsets for NC output.
