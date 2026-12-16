---
name: illustrator-blend-spine
title: "Blend: step spacing, spine replacement and orientation"
description: "Blend Options control interpolation density and orientation, while Replace Spine redirects the transition along another path."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Blend, Replace Spine, Specified Steps, Align to Path]
sources:
  - title: "Create blends"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/create-object-blends.html"
  - title: "Blend Options overview"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/blend-options-overview.html"
  - title: "Modify the spine of blended objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/modify-spine-of-blended-objects.html"
  - title: "Reverse stacking order in blended objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/reverse-stacking-order-in-blended-objects.html"
  - title: "Release or expand blended objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/release-or-expand-blended-objects.html"
---

# Blend: step spacing, spine replacement and orientation

A live blend recalculates the intermediate shapes when you change an endpoint or its connecting path, called the spine.

1. **Pair anchors.** With **Blend (W)** click corresponding anchors on two objects to control which edges meet. For automatic pairing select both and choose `Object > Blend > Make` (**Option+Cmd+B**, Windows **Alt+Ctrl+B**).
2. **Set spacing.** Double-click **Blend**. **Specified Steps** counts only the intermediates. With two sources, N steps give **N + 2** objects in total. **Specified Distance** fixes the pitch. **Smooth Color** calculates steps automatically.

![Count intermediate objects · Two source bars · 8 steps + 2 ends = 10](./assets/setup.svg)

3. **Redirect.** Select the blend and a separate path. Choose `Object > Blend > Replace Spine`. Drag spine anchors or handles with **Direct Selection (A)** to reshape the route.
4. **Orient.** In **Blend Options**, **Align to Page** keeps the page axes as reference. **Align to Path** rotates each step with the local tangent so its vertical axis stays perpendicular to the spine.
5. **Reverse or separate.** Under `Object > Blend`, **Reverse Spine** swaps ends and **Reverse Front to Back** swaps stacking order. **Release** recovers sources. **Expand** keeps the generated steps as objects.

![Orientation on the same spine · Align to Page · Align to Path](./assets/result.svg)
