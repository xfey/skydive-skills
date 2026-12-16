---
name: premiere-pro-nested-picture-in-picture
title: "Nest a layered inset and animate the group as one"
description: "Keep inset footage and labels aligned while reusing one source sequence with different outer transforms."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["nest", "picture in picture", "Motion", "sequence reuse"]
sources:
  - title: "Manage nested sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/edit-nested-sequences/about-nested-sequences.html"
  - title: "Nest sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/edit-nested-sequences/nest-a-sequence-in-another-sequence.html"
  - title: "Animate layers using Properties panel in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-properties-panel.html"
---

# Nest a layered inset and animate the group as one

A demo screen and its labels need to shrink together over a presenter. A later insert uses the same demo full-screen.

1. Place the presenter on V1, demo on V2 and labels on V3. Select just the demo and labels, right-click **Nest**, and name the sequence Demo. Keep presenter audio outside.
2. Select the nested clip. Press **Shift+5** for **Effect Controls > Motion**. On a 1920 × 1080 sequence set **Scale 40%** and **Position 1480, 260** for a top-right inset.

![Labels and footage move as a unit](./assets/nest.svg)

3. Keyframe these values, move ahead 12 frames and set **Scale 100%**, **Position 960, 540**. The internal labels follow the same move.
4. Drag Demo from **Project** to a later point as a nested sequence for an unanimated full-frame instance. Double-click either nest to edit the shared internal label.
5. Source changes propagate to both uses. If you lengthen Demo, trim each outer Out to reveal added frames. For different wording, duplicate the source sequence in Project before reusing it.

![Scale the nested group over 12 frames](./assets/before-after.png)
