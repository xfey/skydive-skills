---
name: premiere-pro-object-mask-title-reveal
title: "Place a title behind a moving subject with Object Mask"
description: "Stack a synchronized foreground copy over type and isolate the subject with a tracked opacity mask."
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

# Place a title behind a moving subject with Object Mask

The foreground copy supplies only the subject. The original supplies the rest of the picture, with the title between them.

1. Keep the original on V1. **Option-drag** (Windows **Alt-drag**) a video-only copy straight up to V3. Align both ends with snapping **S** and add type on V2 with **T**.
2. Select V3 and highlight **Opacity** in **Effect Controls** (**Shift+5**). Choose **Object Mask Tool**. In **Program Monitor** hover over the foreground subject and click its highlighted outline.

![A cutout sits above the type](./assets/occlusion.svg)

3. Use **+** to include missed parts and **−** to remove background patches. If the mask is unassigned, drag it to **Opacity**. Leave **Inverted** off so the title appears around the subject.
4. Track forward and backward from the clearest silhouette. Where available try **Sharp** for hard edges or **Smooth** for softer contours. Refine stray edges where they cross letters.
5. Toggle V3 off and on at the crossing. If the whole picture doubles, realign source frames and match scale on V1 and V3. A thin rim alone usually calls for a small mask contraction.

![Occlusion at the title crossing](./assets/before-after.png)
