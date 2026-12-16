---
name: after-effects-spectrum-ring
title: "Audio Spectrum paths and frequency sampling"
description: "Route source audio to a line or mask path and tune frequency range, band density and timing."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Audio Spectrum", "music visualizer", "mask", "frequency bands"]
sources:
  - title: "Generate effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/generate-effects.html"
---

# Audio Spectrum paths and frequency sampling

With **Path > None**, Start Point and End Point define a straight spectrum. Selecting a mask distributes the frequency bands along its outline.

1. If audio is stretched or processed, precompose it with **Shift+Cmd+C** (Windows **Shift+Ctrl+C**) and move all attributes inside. Name the resulting audio layer `Mix`.

2. Add a composition-sized solid with **Cmd+Y** (Windows **Ctrl+Y**). For a curved spectrum draw a mask on it and set the mask mode to **None** so it won’t clip the effect.

![Circular audio spectrum · Mask path · 64 bands · 128 bands](./assets/diagram.svg)

3. Apply `Effect > Generate > Audio Spectrum`. Choose **Audio Layer > Mix**, set **Path** to the mask and disable **Composite On Original**. Enable **Use Polar Path** for a radial plot from a point, leaving it off for a drawn mask.

4. Set **Start Frequency** and **End Frequency** in Hz. Try **64–128 Frequency Bands** and adjust **Maximum Height** and **Thickness** for separation. **Side Options** chooses either side of the path or both.

5. Shorten **Audio Duration** for quicker response. Adjust **Audio Offset** in milliseconds against a visible waveform peak (**LL**). At 25 fps one frame is 40 ms.
