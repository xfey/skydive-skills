---
name: after-effects-echo-motion-trail
title: "Echo timing, decay and compositing order"
description: "Sample earlier or later frames and choose how their intensity and stacking order change."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Echo", "trails", "Decay", "precompose"]
sources:
  - title: "Using time effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/time-effects.html"
  - title: "Precomposing, nesting, and pre-rendering After Effects compositions"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
---

# Echo timing, decay and compositing order

Echo needs motion in the frames it samples. An outer Position change happens too late in the normal render order.

1. For transform animation, select the animated layers and press **Shift+Cmd+C** (Windows **Shift+Ctrl+C**). Choose **Move all attributes into the new composition**. Footage with internal motion can be sampled directly.

2. Apply `Effect > Time > Echo`. For a precomp keep **Collapse Transformations** off. Keep unrelated backgrounds outside the sampled layer to preserve transparency.

![Echo • 25 fps · Current · −0.04 s · −0.08 s](./assets/diagram.svg)

3. For one frame of delay use **Echo Time (seconds) = −1 ÷ fps**. At 25 fps that is **−0.04**. With **Number of Echoes 6**, the current frame and six earlier samples span 0.24 seconds.

4. Set **Starting Intensity 1**, **Decay 0.7** and **Echo Operator > Composite In Front** to keep the latest pose above the trail.

5. Double the interval to **−0.08** to skip every other frame. Positive values sample ahead, placing the trail in front of travel.
