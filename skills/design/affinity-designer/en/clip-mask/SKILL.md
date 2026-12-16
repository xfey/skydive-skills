---
name: affinity-designer-clip-mask
title: "Layer clipping, masking and Lock Children"
description: "Use layer drop targets to choose which object remains visible and which defines the boundary."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Drop on name", "Drop on thumbnail", "Lock Children", "Mask to Below"]
sources:
  - title: "Affinity Designer 2 · Layer drop zones"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Layers/layerDropZones.html"
  - title: "Affinity Designer 2 · Layer clipping"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Layers/layerClip.html"
  - title: "Affinity Designer 2 · Layer masking"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Layers/LayerMasks.html"
  - title: "Affinity Designer 2 · Move Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_move.html"
---

# Layer clipping, masking and Lock Children

Use layer drop targets to choose which object remains visible and which defines the boundary.

1. In **Window > Layers**, drag the artwork row onto a shape’s **name**. The artwork becomes an indented child clipped to the parent outline. The parent can still display its own fill and stroke.

2. For a mask, reverse the roles. Drag a filled shape onto the artwork’s **thumbnail**. If the artwork is immediately below it, right-click the shape > **Mask to Below**. The shape controls visibility.

![Layer clipping, masking and Lock Children · Drop on name · Drop on thumbnail · Lock Children](./assets/controls.svg)

3. Select the clipping parent with **Move Tool (V)** and enable **Lock Children** to resize its boundary around stationary content. Hold **Space** during resizing to invert the current setting temporarily.

4. Select the clipped child and choose **Layer > Arrange > Move Outside** to release it. For a mask, **Shift-click** its collapsed thumbnail to disable or restore it. A red slash indicates bypass.
