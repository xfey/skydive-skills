---
name: gimp-clone-alignment
title: "Clone source alignment and merged sampling"
description: "Choose whether successive strokes share a source offset or restart at the same point."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Clone", "Sample merged", "Aligned", "Registered", "Fixed"]
sources:
  - title: "GIMP 3.0 — Clone"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-clone.html"
  - title: "GIMP 3.0 — Heal"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-heal.html"
---

# Clone source alignment and merged sampling

Clone copies source pixels directly. A crosshair tracks which area supplies the next dab.

`Tools > Paint Tools > Clone` · **C**

1. Select the image source. **Cmd**-click (Windows/Linux **Ctrl**-click) a sample point, then begin painting at the destination.
2. With **None**, each new stroke returns to the sample origin. **Aligned** keeps the first source-to-target offset across strokes.
3. Registered uses corresponding coordinates across layers or images. Fixed continuously samples the same source point.

![Source point · Offset · Aligned stroke](./assets/diagram.svg)

4. For a separate retouch layer create a transparent layer above the source and enable **Sample merged**. Hide overlays that must stay out of the sample.
5. Use a harder edge for precise boundaries and a soft edge for gradual transitions. Resample before repeated texture becomes obvious.
