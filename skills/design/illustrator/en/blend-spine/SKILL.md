---
name: illustrator-blend-spine
title: "Space a tapered ribbon along a curved blend spine"
description: "Interpolate size and color across ten bars, then control their orientation and direction on a curve."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Blend, Replace Spine, Specified Steps, orientation]
sources:
  - title: "Create blends"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/create-object-blends.html"
  - title: "Blend Options overview"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/blend-options-overview.html"
  - title: "Modify the spine of blended objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/modify-spine-of-blended-objects.html"
---

# Space a tapered ribbon along a curved blend spine

Two end bars plus eight intermediate shapes give ten marks. Use an open curve to keep the two ends distinct.

1. Place a short turquoise bar left of a tall orange bar. With **Blend (W)** click corresponding upper-left corners to pair the same anchors.
2. Select the blend and double-click **Blend**. Set **Spacing > Specified Steps** to **8**. Use **Specified Distance** instead when the pitch must stay fixed as the path grows.

![Count intermediate objects · Two source bars · 8 steps + 2 ends = 10](./assets/setup.svg)

3. Draw an open arc with **Pen (P)**. Select it with the blend and choose `Object > Blend > Replace Spine`.
4. Double-click **Blend** again. Choose **Align to Path** to fan the bars perpendicular to the arc or **Align to Page** to keep them upright.
5. Choose `Object > Blend > Reverse Spine` if the tall end lands on the left. Move the spine handles with **Direct Selection (A)** to refine the bend.

![Orientation on the same spine · Align to Page · Align to Path](./assets/result.svg)
