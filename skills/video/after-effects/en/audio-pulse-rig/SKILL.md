---
name: after-effects-audio-pulse-rig
title: "Audio amplitude keyframes and expression mapping"
description: "Sample channel sliders, smooth amplitude peaks and map their range to a layer property."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Convert Audio to Keyframes", "Both Channels", "smooth", "linear"]
sources:
  - title: "Assorted animation tools in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/assorted-animation-tools/assorted-animation-tools.html"
  - title: "Expression language in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
---

# Audio amplitude keyframes and expression mapping

The keyframe assistant measures the amplitude of audible sources in the work area. It follows signal level, so isolate a rhythmic track for beat-driven animation.

1. Mute other audio layers and set the work area with **B** and **N**. Choose `Animation > Keyframe Assistant > Convert Audio to Keyframes`. Restore the listening mix afterward.

2. Rename the generated **Audio Amplitude** layer `Beat`. Press **U** and read **Both Channels > Slider** on quiet and loud frames. Rename that effect `Level`.

![Amplitude → scale · Quiet ≤ 4 · Peak 18 · Limit 115%](./assets/diagram.svg)

3. On the target layer press **S**. **Option-click** (Windows **Alt-click**) the Scale stopwatch and enter `const a=thisComp.layer("Beat").effect("Level")(1).smooth(0.06,5); value*linear(a,4,18,1,1.15)`.

4. `smooth(0.06,5)` averages five samples over 0.06 seconds. `linear` maps measured levels **4–18** to multipliers **1–1.15** and clamps outside that range. Replace the input limits with the observed floor and peak.

5. Shorten the **0.06 s** smoothing window for sharp attacks. After changing audio timing, regenerate the keys and restore the two names. The conversion is a snapshot.
