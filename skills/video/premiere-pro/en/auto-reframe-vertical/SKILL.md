---
name: premiere-pro-auto-reframe-vertical
title: "Auto Reframe: Aspect Ratio, Motion Tracking and Offset"
description: "Generate a reframed sequence and refine its crop with offsets or a manual path."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Auto Reframe", "aspect ratio", "reframe offset", "motion tracking"]
sources:
  - title: "Add Auto Reframe effect to sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/add-auto-reframe-effect-to-a-sequence.html"
  - title: "Add Auto Reframe effect to video clips in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/add-auto-reframe-effect-to-a-clip.html"
---

# Auto Reframe: Aspect Ratio, Motion Tracking and Offset

Sequence reframing creates a copy. To track just one clip, search **Effects** (**Shift+7**) for **Auto Reframe** and drag it onto the clip.

1. Select a sequence in **Project** and choose **Sequence > Auto Reframe Sequence**. Set **Target Aspect Ratio** to a preset or custom ratio. Set **Resolution** for the required pixel dimensions.

2. **Motion Tracking > Slower Motion** generates fewer keys for slight movement. **Default** follows moderate motion. **Faster Motion** follows abrupt changes with more keys.

![Tracking presets and keyframe density](./assets/tracking.svg)

3. Use **Clip Nesting** for existing motion keyframes or speed changes. If dissolves need handles, inspect those joins after nesting or use the non-nested option for simpler edits.

4. Select the reframed clip. In **Effect Controls** (**Shift+5**) expand **Auto Reframe**. Animate **Reframe Offset** around a drift to shift the crop relative to the generated path.

5. Enable **Overwrite Generated Path** to take manual control with **Adjust Position**. Reposition graphics separately in **Properties** when they need different margins.

![Offset within the new aspect ratio](./assets/before-after.png)
