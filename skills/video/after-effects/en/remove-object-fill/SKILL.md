---
name: after-effects-remove-object-fill
title: "Content-Aware Fill methods and reference frames"
description: "Define a transparent target, limit the fill range and guide object removal with reference frames."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Content-Aware Fill", "object removal", "reference frame", "clean plate"]
sources:
  - title: "Use content-aware fill to remove unwanted objects from your video"
    url: "https://helpx.adobe.com/after-effects/desktop/remove-objects-from-your-videos/content-aware-fill.html"
  - title: "Using the After Effects Mask Tracker"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-mask/rigid-mask-tracking.html"
---

# Content-Aware Fill methods and reference frames

Use a short section where the background appears unobstructed in neighboring frames.

1. Set the work area with **B** and **N**. On the footage draw a close mask around the object and any moving shadow. Select the mask, use `Animation > Track Mask` and correct gaps in **Mask Path**.

2. Set mask mode to **Subtract**. Hide any intact copy underneath. Check that the hole is transparent throughout the work area.

![Fill target · Original · Transparent hole · Rebuilt background](./assets/diagram.svg)

3. Open `Window > Content-Aware Fill`. Set **Range > Work Area**. Choose **Object** for moving targets, **Surface** for planar detail or **Edge Blend** for uniform, low-texture backgrounds.

4. Increase **Alpha Expansion** a few pixels if the outline remains. For changing exposure try **Lighting Correction > Moderate**. Click **Generate Fill Layer**.

5. For texture mismatches hide the failed fill, select the masked layer at a problem frame and click **Create Reference Frame**. Repair in Photoshop, save in place and generate again with the reference visible.

![Obstruction  /  Repaired texture](./assets/preview.png)
