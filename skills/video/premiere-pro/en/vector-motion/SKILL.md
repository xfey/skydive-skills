---
name: premiere-pro-vector-motion
title: "Vector Motion: Layer Transforms, Anchor Point and Scaling"
description: "Transform individual graphic layers or animate a vector graphic as a unit before rasterization."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Vector Motion", "anchor point", "graphics", "scale"]
sources:
  - title: "Edit vector graphics with Vector Motion in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/edit-vector-graphics-using-vector-motion-effect.html"
  - title: "Apply Motion effect to clips in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/apply-motion-effect.html"
---

# Vector Motion: Layer Transforms, Anchor Point and Scaling

Layer transforms change internal layout. Vector Motion acts on the entire graphic while its text and shapes retain vector detail.

1. Select the graphic and use **Window > Properties** to select one layer. Change that layer’s position or scale to alter its relation to the other layers.

2. Press **Shift+5** and expand **Effect Controls > Vector Motion**. Select the heading to show direct manipulation handles in **Program Monitor**.

3. Set **Anchor Point** for the pivot, then **Position** for where that pivot sits in the sequence. Changing only the anchor can shift the visible image.

![Layer scope and pivot behavior](./assets/controls.svg)

4. Adjust **Scale** and **Rotation** around the pivot. Prefer **Vector Motion** for enlarging type and shapes. Standard **Motion** scales the rasterized composite, including bitmap layers.

5. Enable **Toggle Animation** beside a property, move the playhead and change its value. A raster image placed inside the graphic remains limited by its native resolution.
