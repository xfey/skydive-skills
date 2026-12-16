---
name: audition-clip-fades
title: "Clip gain, spot effects and crossfade shapes"
description: "Set local level and effects, then shape paired fades across an overlap."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Clip Gain", "Clip Effects", "Crossfade", "Cosine"]
sources:
  - title: "Match, fade, & mix clip volume with Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/clip-volume-matching-fading-mixing.html"
  - title: "Automate mixes with envelopes in Adobe Audition CC | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/automating-mixes-envelopes1.html"
  - title: "Applying effects while working on multitrack sessions | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
  - title: "Understand how to edit and arrange clips | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/arranging-editing-multitrack-clips.html"
---

# Clip gain, spot effects and crossfade shapes

The overlap sets transition length. Fade handles set the gain trajectory inside that interval.

1. Select a multitrack clip and adjust its **Clip Gain** in `Window > Properties` for a fixed offset. Add points to its yellow volume envelope for changes within the clip. The track fader remains independent.

2. For a spot effect, split around the interval and insert under `Window > Effects Rack > Clip Effects` on the middle clip. Neighboring clips keep their processing.

![Clip gain · Constant offset · Linear · Even change · Cosine · Slow ends · fast middle](./assets/diagram.svg)

3. Drag an upper fade handle inward for duration and vertically for curvature. Overlap two clips on the same track to reveal crossfade handles.

4. Right-click a fade handle. **Symmetrical** links the two curves. **Asymmetrical** lets one side fade sooner. Toggle **Automatic Crossfades Enabled** when overlap should only trim.

5. Hold **⌘** (Ctrl) while dragging to toggle **Linear** and **Cosine**. Cosine starts and ends more slowly, with a steeper middle.
