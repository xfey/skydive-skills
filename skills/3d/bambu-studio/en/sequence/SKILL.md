---
name: bambu-studio-sequence
title: "By layer or by object and head clearance"
description: "Order complete objects and interpret the XY and height limits of sequential printing."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Others", "Special mode", "Print sequence", "By layer", "By object", "Objects"]
sources:
  - title: "Bambu Lab Wiki · Print-by-object"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/sequent-print"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# By layer or by object and head clearance

**Prepare → Process → Others → Special mode → Print sequence**. **By layer** visits all objects at each height, allowing close packing but adding travel between them.

- **By object** finishes one before beginning another. This can reduce cross-object stringing and repeated color changes between single-color objects.

- Drag rows in **Objects** to set order. Move objects on the bed to reveal clearance circles. Separate intersecting zones or use **Arrange** again.

![Conflicting zones / Separated paths](./assets/controls.svg)

- A completed object can also collide with the rods or gantry. Check height warnings for parts sharing a Y range. Placing the tallest last can free the earlier passes.

- Verify the active plate’s **Print sequence** override. If collision warnings persist, move a part to another plate or return to **By layer**.
