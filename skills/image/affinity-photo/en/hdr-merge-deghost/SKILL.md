---
name: affinity-photo-hdr-merge-deghost
title: "32-bit HDR Merge and deghosting"
description: "Align exposure brackets, compare deghosted and original merges and retain a linear HDR output."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Tone Mapping", "Deghosting", "Exposure bracket", "New HDR Merge", "Sources"]
sources:
  - title: "Affinity Photo 2 · Merging to 32-bit HDR"
    url: "https://affinity.help/photo2/en-US.lproj/pages/HDR/hdr_merging.html"
  - title: "Affinity Photo 2 · Tone mapping HDR images"
    url: "https://affinity.help/photo2/en-US.lproj/pages/HDR/hdr_tonemapping.html"
  - title: "Affinity Photo 2 · Sources panel"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panels/sourcesPanel.html"
---

# 32-bit HDR Merge and deghosting

Align exposure brackets, compare deghosted and original merges and retain a linear HDR output.

1. Open **File > New HDR Merge** and **Add** bracketed exposures. Use **Scaling** for position and size changes or **Perspective** for shifts in viewpoint.

2. Enable **Automatically Remove Ghosts** for movement between exposures. Apply **Noise reduction** as needed. The merge creates a floating-point 32-bit document.

![32-bit HDR Merge and deghosting · Exposure bracket · New HDR Merge · Sources](./assets/controls.svg)

3. Leave **Tone map HDR image** enabled to enter **Tone Mapping Persona** automatically. Clear it for manual repair in Photo. With deghosting enabled, **Sources** includes both original and corrected composites.

4. In **Sources**, select the version to sample, disable **Toggle source preview** and paint with the **Clone Brush Tool** on the merge. Export **OpenEXR** to retain unbounded linear values or tone-map a separate rendition for standard displays.
