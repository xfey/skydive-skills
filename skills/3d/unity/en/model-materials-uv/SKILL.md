---
name: unity-model-materials-uv
title: "FBX material remaps and lightmap UV charts"
description: "Separate embedded resources from the model and generate padded, non-overlapping bake coordinates."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["FBX", "Extract Materials", "Lightmap UVs", "Pack Margin"]
sources:
  - title: "Unity 6 · Materials tab"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/FBXImporter-Materials.html"
  - title: "Unity 6 · Generate lightmap UVs"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/LightingGiUvs-GeneratingLightmappingUVs.html"
---

# FBX material remaps and lightmap UV charts

**Project → FBX → Inspector → Materials**

Separate embedded resources from the model and generate padded, non-overlapping bake coordinates.

- Set **Material Creation Mode** to import source slots. **None** skips creation and uses the default material.

- With embedded materials use **Extract Textures** for embedded images and **Extract Materials** for editable external material assets.

- Assign existing assets under **Remapped Materials**. The slot references the external asset across reimports. Apply changes.

![Embedded Inside FBX · Remap External material · UV2 Padded charts](./assets/controls.svg)

- Open **Model → Generate Lightmap UVs** if the second UV channel lacks a usable unwrap. Leave it off to keep authored lightmap UVs.

- A lower **Hard Angle** introduces more chart seams. Lower **Angle Error** and **Area Error** restrict distortion but may fragment charts.

- Choose calculated margins using minimum lightmap resolution and object scale or set **Pack Margin** manually. Apply and inspect UV overlap after baking.
