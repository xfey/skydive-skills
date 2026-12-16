---
name: illustrator-photo-mockup
title: "Mockup panel: surface fitting and symbol editing"
description: "Mockup fits vector art to a bitmap surface and keeps its position separate from the editable symbol content."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Mockup, surface fitting, bitmap, symbols]
sources:
  - title: "Create mockups for images"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/create-mockups-for-images.html"
  - title: "Edit mockups"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/edit-mockups.html"
---

# Mockup panel: surface fitting and symbol editing

Mockup infers surface geometry from the image. The same graphic can appear wider on a front surface and compressed near a curved edge.

1. **Prepare the selection.** Group vector parts with **Cmd+G** (Windows **Ctrl+G**). Leave the bitmap outside that group. Use **Selection (V)** to select both.
2. **Create.** In `Window > Mockup` click **Create Mockup**. For built-in templates, select just the vector art and choose **Preview Mockup**. In mainland China and Russia the Illustrator add-on is required through Creative Cloud desktop.

![Mockup · surface fitting · Bitmap and vector artwork · Centered placement](./assets/setup.svg)

3. **Fit.** Drag the artwork across the image. Its shape adapts to the surface under it. Click outside the image to fix the position.
4. **Reposition or redraw.** Use `Window > Properties` > **Edit Contents** to move the artwork again. To edit the symbol itself, double-click the mockup group, then double-click the artwork.
5. **Exit or separate.** Press **Esc** to exit each editing level. Select the mockup and click **Release** in the panel to separate the vector artwork from the image.

![Placement and symbol content · Side placement follows curvature · Edit the symbol artwork](./assets/result.svg)
