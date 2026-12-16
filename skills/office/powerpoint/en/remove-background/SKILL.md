---
name: powerpoint-remove-background
title: "Remove Background and refine the cutout"
description: "Refine PowerPoint’s foreground detection with short keep and remove strokes."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Remove Background, Mark Areas to Keep, Mark Areas to Remove, PNG]
sources:
  - title: "Remove the background of a picture in Office | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/graphics-visuals/remove-the-background-of-a-picture-in-office"
  - title: "Crop a picture in Office | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/graphics-visuals/crop-a-picture-in-office"
---

# Remove Background and refine the cutout

Select a bitmap and choose `Picture Format > Remove Background`. Magenta covers pixels scheduled for removal. If a marquee appears, expand it to enclose the entire foreground.

1. Choose **Mark Areas to Keep** and draw a short stroke inside missing detail. Let PowerPoint recalculate the surrounding region before adding another mark.

2. Use **Mark Areas to Remove** inside trapped background regions or holes. Keep the stroke on one side of the boundary. The stroke samples an area rather than tracing a path.

![Detection (Magenta) · Refine (+   −) · Keep Changes (PNG)](./assets/remove-background.svg)

3. Click **Keep Changes** to show lower layers through the cutout. Reopen **Remove Background** to revise marks or choose **Discard All Changes** to restore the background.

4. For a reusable cutout, right-click > **Save as Picture** and select PNG. JPEG flattens transparency. Vector icons use editable paths instead of this tool.
