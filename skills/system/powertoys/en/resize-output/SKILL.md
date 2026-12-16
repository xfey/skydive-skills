---
name: powertoys-resize-output
title: "Control Image Resizer output and metadata"
description: "Handle mixed orientations, name resized copies and choose what file information survives."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Image Resizer", "Orientation", "Metadata", "Encoding"]
sources:
  - title: "Image Resizer · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/image-resizer"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/imageresizer/ui/Strings/en-us/Resources.resw"
  - title: "ResizeOperation.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/imageresizer/ui/Models/ResizeOperation.cs"
  - title: "Settings.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/imageresizer/ui/Properties/Settings.cs"
---

# Control Image Resizer output and metadata

Handle mixed orientations, name resized copies and choose what file information survives.

1. Right-drag selected images to the destination folder in File Explorer and choose the resize action. For copies alongside the originals use **Resize with Image Resizer** on the selection.

2. **Ignore the orientation of pictures** pairs the smaller preset dimension with the shorter image side. A landscape box can become a portrait box.

3. Leave original replacement off for copies. **Remove metadata that doesn't affect rendering** strips supplementary properties while retaining rendering information such as orientation.

![Orientation — Match short side → Folder pattern — %2\%1 → Metadata — Keep orientation](./assets/diagram.svg)

4. In **PowerToys Settings > Image Resizer > File**, `%2\%1` groups original names by preset. `%3` and `%4` are requested width and height. PowerToys 0.102 passes actual width to `%5` and height to `%6` in its resize code, reversing the order listed in Learn. Modification date retention is optional.

5. **Fallback encoding** applies only if the source format cannot be written. JPEG quality, PNG interlacing and TIFF compression affect their respective encoders.
