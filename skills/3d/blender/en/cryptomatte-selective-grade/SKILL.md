---
name: blender-cryptomatte-selective-grade
title: "Isolate a product for grading with Cryptomatte"
description: "Pick multiple object IDs in the Compositor and use their matte to localize a saturation change."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Cryptomatte", "Compositor", "render passes", "mask", "grading"]
sources:
  - title: "Blender 4.5 · Passes"
    url: "https://docs.blender.org/manual/en/4.5/render/layers/passes.html"
  - title: "Blender 4.5 · Cryptomatte Node"
    url: "https://docs.blender.org/manual/en/4.5/compositing/types/mask/cryptomatte.html"
  - title: "Blender 5.0 · Introduction"
    url: "https://docs.blender.org/manual/en/5.0/compositing/introduction.html"
  - title: "Blender 5.0 · Group Output"
    url: "https://docs.blender.org/manual/en/5.0/compositing/types/output/group_output.html"
  - title: "Blender 5.0 · Hue/Saturation/Value Node"
    url: "https://docs.blender.org/manual/en/5.0/compositing/types/color/adjust/hue_saturation.html"
---

# Isolate a product for grading with Cryptomatte

A multipart product can share one correction even when its parts use different materials.

1. In `View Layer Properties → Passes → Cryptomatte` enable **Object** and render with **F12**. For separation by finish choose **Material** before rendering.
2. In the Compositor choose **Use Nodes** in 4.5 or **New** in 5.0. Add **Cryptomatte** with **Shift+A**, source **Render**, and select the rendered layer ending in **CryptoObject** (or **CryptoMaterial** for the material pass).
3. Connect **Pick → Viewer** and enable **Backdrop**. Click **+** on Cryptomatte and sample each part. Use **−** to remove a stray ID. The current node reads the passes directly.

![Picking IDs · Pick · three IDs · Matte · two selected](./assets/setup-matte.svg)

4. Connect **Render Layers · Image** to **Hue/Saturation/Value · Image**, and **Matte** to **Fac** (4.5) or **Factor** (5.0). Set **Saturation 0.65**. White applies the correction and gray preserves partial coverage.
5. Send the result to **Viewer** and **Composite** in 4.5. In 5.0 use the first image input on the active **Group Output** for the final render.
6. In 5.0 enable `Output Properties → Post Processing → Pipeline → Compositing`. If the picker reads nothing, render again after enabling the pass and confirm the scene and layer.

![Selective saturation · HSV · Factor · HSV · Image · Final output](./assets/result-net.svg)
