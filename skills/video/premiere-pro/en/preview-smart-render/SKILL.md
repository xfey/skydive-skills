---
name: premiere-pro-preview-smart-render
title: "Preview Files and Smart Rendering: Range, Reuse and Codec Matching"
description: "Render playback ranges, reuse previews during export and identify frames eligible for direct copying."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["render previews", "smart rendering", "Use Previews", "codec"]
sources:
  - title: "Render sequence sections in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/render-sequences-for-playback/render-a-section-of-a-sequence.html"
  - title: "Use preview files when rendering in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/render-sequences-for-playback/use-preview-files-when-rendering.html"
  - title: "Smart rendering supported formats in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/render-sequences-for-playback/smart-rendering-supported-formats.html"
---

# Preview Files and Smart Rendering: Range, Reuse and Codec Matching

Previews cache processed frames. Smart rendering copies compatible compressed frames into an output without another encode.

1. Open **Sequence > Sequence Settings > Video Previews**. Choose preview format, codec and size. Reduced dimensions help playback but limit detail if reused for export.

2. Mark **I / O**. **Sequence > Render Effects In to Out** (**Return**, Windows **Enter**) renders red sections. **Render In to Out** includes yellow sections too.

3. Green bars indicate rendered previews. An edit invalidates affected previews. **Sequence > Delete Render Files** clears generated previews without removing source clips.

![Render bar status and range commands](./assets/controls.svg)

4. Press **Cmd+M** (Windows **Ctrl+M**) and enable **Media File > General > Use Previews** to reuse valid renders. A different export codec still requires encoding.

5. For smart rendering, match supported codec and container combinations, frame size, rate and bitrate, for example compatible ProRes in QuickTime. Changed pixels require rendering before they can be reused.
