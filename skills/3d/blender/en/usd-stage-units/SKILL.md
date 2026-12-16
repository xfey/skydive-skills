---
name: blender-usd-stage-units
title: "USD stage units, up axis and asset references"
description: "Map metersPerUnit and upAxis to scene transforms while preserving the root hierarchy and texture references."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["USD", "metersPerUnit", "upAxis", "Root Prim", "USDZ"]
sources:
  - title: "Blender 4.5 · Universal Scene Description"
    url: "https://docs.blender.org/manual/en/4.5/files/import_export/usd.html"
  - title: "Blender 5.0 · Universal Scene Description"
    url: "https://docs.blender.org/manual/en/5.0/files/import_export/usd.html"
---

# USD stage units, up axis and asset references

Stage units describe the real length of one coordinate unit. A value of 0.01 represents centimeters.

- Open **File → Export → Universal Scene Description**. Use **.usda** for readable text, **.usdc** for binary layers or **.usdz** for a package. Set **Root Prim** to a path such as `/Root` to group exported objects.

- Under **Units** choose the receiving stage’s unit. For custom units set **Meters Per Unit**. A stage distance of 250 at 0.01 represents **2.5 m**.

- Keep Z up for a Z-up stage. Enable **Convert Orientation** and choose Y up for a Y-up destination. Blender automatically rotates Y-up stages on import.

![USD coordinate to physical length](./assets/controls.svg)

- With **Relative Paths** keep referenced files beside the exported hierarchy at their recorded paths. Choose **Export Textures → New Path** to copy images into a neighboring textures folder.

- Use **File → Import → Universal Scene Description**. **Apply Unit Conversion Scale** uses stage metadata in addition to **Scale**. Start at 1 to avoid applying the conversion twice.
