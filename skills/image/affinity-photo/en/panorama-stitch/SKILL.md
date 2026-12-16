---
name: affinity-photo-panorama-stitch
title: "Panorama alignment, seam masks and edge fill"
description: "Correct the source mesh and overlap contributions before cropping or reconstructing transparent borders."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Inpaint Missing Areas", "Panorama", "Stitch Panorama", "Source image mask", "Crop to Opaque"]
sources:
  - title: "Affinity Photo 2 · Stitching panoramas"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panorama/panorama_stitching.html"
  - title: "Affinity Photo 2 · Editing panoramas"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panorama/panorama_editing.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Panorama alignment, seam masks and edge fill

Correct the source mesh and overlap contributions before cropping or reconstructing transparent borders.

1. Choose **File > New Panorama > Add**, load overlapping frames and click **Stitch Panorama**. Select the required preview under **Panoramas** and click **OK** to enter editing.

2. Press **A** for **Transform Source Image Tool**. Drag a frame’s center handle to reposition it. Adjust corner handles to fit the source mesh to matching features along the overlap.

![Panorama alignment, seam masks and edge fill · Stitch Panorama · Source image mask · Crop to Opaque](./assets/controls.svg)

3. Select a source first. Paint with **Add to Source Image Mask** (**L**) to bring in its content. Use **Erase from Source Image Mask** (**U**) to withdraw it and reveal the alternate contribution.

4. Press **C** and choose **Crop to Opaque** to exclude transparency. To retain a wider frame, enable **Inpaint Missing Areas** before **Apply** so rendering reconstructs the missing edges.
