---
name: affinity-photo-layer-drop-zones
title: "Clipping and masking drop zones in Layers"
description: "Distinguish a child clipped to its parent, a mask controlling the parent and an ordinary reorder."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Clipping", "Masking", "Layers", "Thumbnail", "Name", "Gap"]
sources:
  - title: "Affinity Photo 2 · Layer drop zones"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/layerDropZones.html"
  - title: "Affinity Photo 2 · Layer clipping"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LayerOperations/clipping.html"
  - title: "Affinity Photo 2 · Layer masks"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/LayerMasks.html"
---

# Clipping and masking drop zones in Layers

Distinguish a child clipped to its parent, a mask controlling the parent and an ordinary reorder.

1. In **Layers**, drag onto the target **thumbnail** to mask it. Look for the short vertical blue indicator or a thumbnail outline. The dragged layer controls the target’s visibility.

2. Drag onto the **name** to clip. Look for a horizontal highlight across the row or a row outline. The indented child keeps its own color but appears only inside the parent’s visible shape.

![Clipping and masking drop zones in Layers · Thumbnail · Name · Gap](./assets/controls.svg)

3. A full-width line **between** rows changes stacking order. Expand the parent to inspect nesting. Drag above or below the parent bar to return a child to that level.

4. Use **Arrange > Move Inside** to clip to the object above or **Move Outside** to reverse it. With the Move Tool, **Lock Children** preserves child size as the parent resizes. Hold **Space** to reverse this temporarily.
