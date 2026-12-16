---
name: affinity-designer-blend-ranges
title: "Tonal blending with layer ranges"
description: "Fade selected tones of a texture or expose highlights from the layers underneath."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Source shadows", "Underlying highlights", "Soft transition", "Blend Options"]
sources:
  - title: "Affinity Designer 2 · Layer blend ranges"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Layers/layerBlendRanges.html"
  - title: "Affinity Designer 2 · Quick FX panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/layerFxPanel.html"
---

# Tonal blending with layer ranges

Fade selected tones of a texture or expose highlights from the layers underneath.

1. Select the texture layer and click **Layers > Blend Options**. Choose a composite or individual channel. Each graph runs from shadows on the left to highlights on the right.

2. In **Source Layer Ranges**, pull the left node down to fade dark source pixels. Add a point farther right at full height to keep midtones and highlights opaque.

![Tonal blending with layer ranges · Source shadows · Underlying highlights · Soft transition](./assets/controls.svg)

3. In **Underlying Composition Ranges**, lower the right node to let bright areas beneath the texture show through. The controlling tones now come from the underlying composite.

4. Click a line to insert points, then set **In** for the tonal value and **Out** for its opacity. Clear **Linear** to interpolate smoothly. Select an added point and press **Delete** (**Backspace**) to simplify the transition.
