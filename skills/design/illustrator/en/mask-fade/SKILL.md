---
name: illustrator-mask-fade
title: "Clipping masks and opacity masks: boundaries, luminance and links"
description: "Clipping masks constrain the visible outline, while opacity masks use grayscale values to vary transparency within it."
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

# Clipping masks and opacity masks: boundaries, luminance and links

Both masks preserve the underlying artwork. Apply an opacity mask to a clipping group to combine a hard boundary with a gradual fade.

1. **Clip.** Place a vector path above the artwork, select both and choose `Object > Clipping Mask > Make` (**Cmd+7**, Windows **Ctrl+7**). The top path defines the boundary and loses its fill and stroke.
2. **Reposition.** Expand the clipping group entry in `Window > Layers`. Select the content or clipping path alone to move it independently. `Object > Clipping Mask > Release` separates them.

![A vector path sets the crop · Circle above the image · Hard clipping boundary](./assets/setup.svg)

3. **Mask by luminance.** Place grayscale artwork above the group, select both and click **Make Mask** in `Window > Transparency`. White reveals, black hides and middle gray gives partial opacity.
4. **Edit the mask.** Click the right thumbnail. Use **Gradient (G)** to set the transition length. **Clip** hides areas outside the mask artwork. **Invert Mask** reverses light and dark.
5. **Change the link.** Click the chain between thumbnails to move the mask independently. Click the left thumbnail to resume editing artwork. **Shift**-click the mask thumbnail to disable or restore it.

![Brightness controls visibility · White to black mask · Right edge fades to transparent](./assets/result.svg)
