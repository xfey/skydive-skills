---
name: davinci-resolve-alpha-graphics-master
title: "Export Alpha in QuickTime with Straight or Premultiplied RGB"
description: "Preserve translucent edges in a single-clip export and diagnose straight versus premultiplied alpha fringes."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [alpha, DNxHR 444, ProRes 4444, transparency, Deliver]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Editor’s Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Visual Effects Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 187 · Export Alpha Channels, p. 4023"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Export Alpha in QuickTime with Straight or Premultiplied RGB

**Export Alpha** preserves the composite’s opacity. White is opaque, black is transparent and gray carries partial coverage. A full-frame solid underneath makes the whole output opaque.

1. On `Edit` (**Shift+4**) disable the underlying picture tracks and any solid generator. In Fusion, set the base `Background > Alpha` to **0** if it fills the frame. View the final alpha to see gray edges along soft contours.
2. Mark the complete animation with **I** and **O**. Open `Deliver` (**Shift+8**) → `Custom Export > Single clip`. Choose the In/Out range and disable audio for a silent graphic.

![A white core, gray shadow and transparent background](./assets/alpha.svg)

3. Set `Format > QuickTime` and choose **DNxHR 444** or **Apple ProRes 4444** where available. Enable `Export Alpha` below frame rate. A missing checkbox usually means the codec or type lacks alpha support.
4. Where exposed, set `Alpha Mode` to the receiving app’s convention. At 50% alpha, white is stored as **RGB 1.0** in Straight and **0.5** in Premultiplied. Multiplying the premultiplied value again darkens the edge to **0.25**.
5. Render and reimport over contrasting backgrounds. If edges look dark or bright, right-click the imported file → `Clip Attributes > Video > Alpha Mode` and match the export setting.

![The same half-transparent edge stored two different ways](./assets/math.svg)
