---
name: affinity-photo-tone-mapping
title: "Tone Mapping compression and local contrast"
description: "Fit extended values into a display range while controlling midtones, local detail and SDR clipping."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Tone Mapping", "SDR", "HDR input", "Tone Compression", "Local Contrast"]
sources:
  - title: "Affinity Photo 2 · Tone mapping HDR images"
    url: "https://affinity.help/photo2/en-US.lproj/pages/HDR/hdr_tonemapping.html"
  - title: "Affinity Photo 2 · Using overlays"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Raw/usingOverlays.html"
  - title: "Affinity Photo 2 · Personas"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Introduction/about_Personas.html"
---

# Tone Mapping compression and local contrast

Fit extended values into a display range while controlling midtones, local detail and SDR clipping.

1. Select a pixel layer and click **Tone Mapping Persona**. A default map appears in **Tone Map**. RAW and Image layers may rasterize on entry. The Persona also accepts 8-bit and 16-bit documents.

2. Raise **Tone Compression** to fit a wider input span. **Exposure** shifts overall level, **Black Point** sets shadow clipping and **Brightness** shifts midtones.

![Tone Mapping compression and local contrast · HDR input · Tone Compression · Local Contrast](./assets/controls.svg)

3. **Local Contrast** restores separation near edges. Use **Shadows & Highlights** to adjust the two ends separately. For a spatial correction, add a brush or gradient overlay and adjust that region’s exposure.

4. **Clamp to SDR** caps remaining values above 1. Enable it for bounded output after shaping the highlights. **Apply** commits the mapping to the selected layer.
