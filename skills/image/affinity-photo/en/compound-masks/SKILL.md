---
name: affinity-photo-compound-masks
title: "Compound masks and live Boolean operations"
description: "Combine editable masks with Add, Subtract, Intersect or Xor while retaining each component."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Compound Mask", "Boolean", "Add", "Subtract", "Intersect", "Xor"]
sources:
  - title: "Affinity Photo 2 · Compound layer masks"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/compoundMasks.html"
  - title: "Affinity Photo 2 · Layer masks"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Layers/LayerMasks.html"
---

# Compound masks and live Boolean operations

Combine editable masks with Add, Subtract, Intersect or Xor while retaining each component.

1. Select the target and choose **Layer > New Compound Mask Layer**. With no selected layer the container appears at the top of the stack. Drag at least two masks onto its entry.

2. Expand the compound and click the upper mask’s mode icon. For binary masks, **Add** joins the white regions and **Intersect** keeps only their overlap.

![Compound masks and live Boolean operations · Add · Subtract · Intersect · Xor](./assets/controls.svg)

3. **Subtract** cuts the upper region B out of the lower A. Swapping order reverses the cut. **Xor** retains either region except their common area.

4. **⌥-click** (**Alt+click**) a thumbnail to isolate a mask. Paint on one component or toggle its visibility to change the result. **Release Mask** removes a component from the compound.
