---
name: illustrator-mask-fade
title: "Clip a photo to a circle and fade one edge"
description: "Nest a hard vector crop inside a grayscale opacity mask and reposition each independently."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [clipping mask, opacity mask, Transparency, gradient]
sources:
  - title: "Hide parts of objects with clipping masks"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/edit-objects/hide-parts-of-objects-with-clipping-masks.html"
  - title: "Adjust transparency using opacity masks"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/create-transparency-using-opacity-masks.html"
  - title: "Clip and invert opacity masks"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/invert-or-clip-opacity-masks.html"
---

# Clip a photo to a circle and fade one edge

The circle sets the boundary. White in the second mask reveals the artwork, black hides it and gray gives partial transparency.

1. Place a vector circle above the photo in `Window > Layers`. Select both and press **Cmd+7** (Windows **Ctrl+7**) for `Object > Clipping Mask > Make`.
2. Expand the clip group in **Layers** and target only the photo to move the subject within the fixed circle. Reselect the entire group.

![A vector path sets the crop · Circle above the image · Hard clipping boundary](./assets/setup.svg)

3. Cover the group with a white-to-black gradient rectangle. With **Gradient (G)** drag left to right. Select the rectangle and group, then click **Make Mask** in `Window > Transparency`.
4. Click the right thumbnail and use **G** to move the black stop inward for an earlier fade. Use **Invert Mask** to swap ends. **Clip** hides any artwork outside the rectangle.
5. Click the left thumbnail to resume editing artwork. Click the chain between thumbnails to unlink before moving the mask independently.

![Brightness controls visibility · White to black mask · Right edge fades to transparent](./assets/result.svg)
