---
name: gimp-animation-optimize
title: "GIF frame optimization and reconstruction"
description: "Reduce repeated pixel data and recover complete layers for editing."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Optimize (for GIF)", "Unoptimize", "Playback", "Frames", "Output"]
sources:
  - title: "GIMP 3.0 — Optimize"
    url: "https://docs.gimp.org/3.0/en/plug-in-optimize.html"
  - title: "GIMP 3.0 — Playback"
    url: "https://docs.gimp.org/3.0/en/plug-in-animationplay.html"
---

# GIF frame optimization and reconstruction

Optimized frames may contain only differences from previous frames. Viewing an individual layer can therefore be misleading.

`Filters > Animation > Optimize (for GIF)`

1. Start with a complete frame stack and save the XCF. Run optimization to generate a second image with redundant pixels removed.
2. Compare layer bounds and disposal suffixes. A small difference layer depends on the previous frame remaining visible.
3. Use `Filters > Animation > Playback` to check both frame transitions and the jump from last to first.

![Full frames · Difference · Reconstructed](./assets/diagram.svg)

4. Before moving or repainting optimized frames choose `Filters > Animation > Unoptimize` to reconstruct complete frames in a new image.
5. Export as animated GIF without forcing one disposal mode across all frames. Compare file sizes because rapidly changing content leaves little to reuse.
