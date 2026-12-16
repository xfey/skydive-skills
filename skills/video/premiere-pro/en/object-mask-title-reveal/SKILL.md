---
name: premiere-pro-object-mask-title-reveal
title: "Object Mask: Selection Refinement, Tracking and Opacity"
description: "Add or subtract object regions, track the selection and composite a moving foreground with an opacity mask."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Object Mask", "occlusion", "opacity", "foreground", "title reveal"]
sources:
  - title: "Object Masking in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-masks/object-masking.html"
  - title: "Refine and combine masks in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-masks/refining-and-combining-masks.html"
  - title: "Apply effects to existing unassigned masks in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-masks/apply-effects-to-existing-unassigned-masks.html"
  - title: "Track masks in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-masks/track-masks.html"
---

# Object Mask: Selection Refinement, Tracking and Opacity

Assign the mask to **Opacity** to cut out a subject or to an effect to limit only that effect.

1. For foreground occlusion, **Option-drag** (Windows **Alt-drag**) a video copy from V1 to V3. Toggle snapping with **S** to align source frames. Place the layer to obscure on V2.

2. Select V3 and highlight **Opacity** in **Effect Controls** (**Shift+5**). Choose **Object Mask Tool**. In **Program Monitor** hover over the foreground subject and click its highlighted outline.

![Opacity mask above a middle layer](./assets/occlusion.svg)

3. Use **+** to include missed regions and **−** to subtract background. Drag an unassigned mask onto **Opacity**. **Inverted** exchanges the retained and hidden regions.

4. Track forward and backward from a clear silhouette. Correct the selection where contours change. Where available compare **Sharp** for hard edges with **Smooth** for softer contours.

5. Toggle V3 off and on at the crossing. If the whole picture doubles, realign source frames and match scale on V1 and V3. A thin rim alone usually calls for a small mask contraction.

![Foreground overlap at a mask edge](./assets/before-after.png)
