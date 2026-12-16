---
name: premiere-pro-morph-cut
title: "Morph Cut: Face Tracking, Alignment and Duration"
description: "Control frame analysis and the transition interval around similar face positions."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Morph Cut", "jump cut", "transition", "face tracking"]
sources:
  - title: "Morph Cut overview in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/morph-cut-overview.html"
  - title: "Apply Morph Cut to smooth jump cuts in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/apply-morph-cut-to-smoothen-jump-cuts.html"
  - title: "Adjust Morph Cut transition options in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/morph-cut-transition-options.html"
---

# Morph Cut: Face Tracking, Alignment and Duration

Morph Cut combines face tracking and interpolation. A single visible face, similar framing and a static background give the tracker consistent features.

1. Place adjacent shots on one track. Use **Rolling Edit** (**N**) to bring similar expressions together near a speech pause. Keep unused frames on both sides.

2. Press **Shift+7** and drag **Video Transitions > Dissolve > Morph Cut** onto the video edit. **Analyzing in background** appears in the Program Monitor.

3. Double-click the transition for **Set Transition Duration**. Try 10–20 frames. Shorter spans reduce visible distortion but leave less time to bridge motion.

![Analysis window around the edit](./assets/controls.svg)

4. Press **Shift+5** for **Effect Controls > Alignment**. Start with **Center at Cut**. Drag the transition slightly off center to weight one side. Changes trigger fresh analysis.

5. Step with **← / →** after analysis. If mouths double or the background warps, change the cut frames. Treat the audio edit separately with an audio crossfade.
