---
name: gimp-animation-layers
title: "GIF and WebP animation frames and timing"
description: "Control frame order, per-layer delays, disposal and looping."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Playback", "GIF", "WebP", "Frame delay", "Disposal"]
sources:
  - title: "GIMP 3.0 — Playback"
    url: "https://docs.gimp.org/3.0/en/plug-in-animationplay.html"
  - title: "GIMP 3.0 — Export Image as GIF"
    url: "https://docs.gimp.org/3.0/en/file-gif-export.html"
  - title: "GIMP 3.0 — Export Image as WebP"
    url: "https://docs.gimp.org/3.0/en/file-webp-export.html"
---

# GIF and WebP animation frames and timing

GIMP reads animation layers from bottom to top. Layer names can carry timing and disposal instructions.

`Filters > Animation > Playback`

1. Prepare one layer per frame on the same canvas. Start playback, pause and step through the sequence to verify order and alignment.
2. Rename a layer with a suffix such as **(100ms)** for a tenth of a second. Equal delays of 100 ms give **10 fps**.
3. Use **(replace)** for independent full frames and **(combine)** for cumulative changes in GIF. Test transparent areas for trails.

![Bottom first · 100 ms · Combine](./assets/diagram.svg)

4. Use `File > Export As` with **.gif** or **.webp** and enable animation. Set looping and fallback delay. Leave the all-frames override off to retain individual delays.
5. GIF needs a limited palette and binary transparency. WebP supports full color and partial alpha. Reopen the exported animation to inspect timing and disposal.
