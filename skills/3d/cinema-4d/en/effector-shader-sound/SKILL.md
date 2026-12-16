---
name: cinema-4d-effector-shader-sound
title: "Shader sampling and Sound probes"
description: "Translate brightness or audio frequency bands into clone transforms and color."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["MoGraph", "Effector", "Shader", "Sound", "Distribution"]
sources:
  - title: "Cinema 4D 2026 · Shader · Shading"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OESHADER-ID_MG_SHADER_GROUPSHADER.html"
  - title: "Cinema 4D 2026 · Sound · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OESOUND-ID_MG_BASEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Plain · Parameter"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEPLAIN-ID_MG_BASEEFFECTOR_GROUPPARAMETER.html"
---

# Shader sampling and Sound probes

Translate brightness or audio frequency bands into clone transforms and color.

- With a Cloner selected choose **MoGraph → Effector → Shader**. In **Shading** load a grayscale gradient. Set a positive Y offset in Parameter to turn luminance into height.

- For texture-based sampling link the intended material tag and check its projection. To pass the sampled RGB to clones choose **Color Mode → Effector Color**.

![Shader (Black → White) · Sound (Low → High) · Distribution (Probe → Clone)](./assets/controls.svg)

- In **Sound → Effector** load a sound track. **Add Probe** inserts a range on the amplitude/frequency graph. Narrow its low and high frequency limits to isolate a band.

- Use multiple probes and choose **Iterate** to cycle them across clones or **Distribute** to spread them in groups. Adjust the probe range before raising the global Strength.
