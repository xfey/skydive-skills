---
name: audition-automation-modes
title: "Automation write modes and keyframe thinning"
description: "Control when fader moves start recording and what happens when a control is released."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Read", "Write", "Latch", "Touch", "Automation"]
sources:
  - title: "Automate mixes with envelopes in Adobe Audition CC | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/automating-mixes-envelopes1.html"
---

# Automation write modes and keyframe thinning

The dashed line shows existing automation. The shaded interval represents contact with a control during playback.

1. In the Editor or Mixer open **Track Automation Mode**. **Off** ignores track envelopes during playback and mixdown. **Read** follows existing points without recording moves.

2. **Write** overwrites from playback start, even before the first move. Use **Protect The Parameter** in the lane for a parameter that must stay intact.

![Write · From playback start · Latch · Hold until stop · Touch · Return after release](./assets/diagram.svg)

3. **Latch** begins with the first adjustment and continues writing the last value after release until playback stops.

4. **Touch** returns to the prior curve after release. In **Multitrack** preferences set **Automatch Time** from 0 to 5 seconds for the return.

5. **Linear Edit Point Thinning** removes redundant static points. **Minimum Time Interval Thinning** spaces recorded points farther apart. Return to **Read** for playback.
