---
name: capcut-green-screen-key
title: "Key a green screen without losing fine edges"
description: "Combine a rough mask with Chroma key and tune the edge against contrasting backgrounds."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Chroma key, green screen, Remove BG, mask, feather]
sources:
  - title: "How to Remove Green Screen in CapCut: A 2025 Guide"
    url: "https://www.capcut.com/resource/how-to-remove-green-screen-in-capcut"
  - title: "How Can I Fix the Chroma Key Feature Not Working in CapCut?"
    url: "https://www.capcut.com/help/chroma-key-feature"
  - title: "How to Remove Green Screen on Capcut PC · Northern Viking Everyday"
    url: "https://www.youtube.com/watch?v=zDsEoEKDrrA"
  - title: "剪映通过颜色抠图，色度抠图 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1a7MSzYEeS/"
---

# Key a green screen without losing fine edges

A rectangular mask can exclude stands and dark corners before you sample the screen. This leaves a narrower range of greens for the key to remove.

1. Place the green-screen shot above the replacement scene. Select the upper clip and open `Video > Mask > Rectangle`. Keep the subject’s widest gesture inside the rectangle. Keyframe the mask position if the subject crosses it.
2. Under `Video > Remove BG > Chroma key` (older builds use **Cutout**), use the color picker on mid-green close to the shoulder. Avoid the bright hotspot and the green reflected in hair.

![Mask bounds and three possible color samples](./assets/sample.svg)

3. Increase **Intensity** (**Strength** in some versions) until the last green patch clears. If a sleeve turns transparent first, resample the darker patch and lower the slider. Adjust **Shadow** a little at a time for the dark rim.
4. Temporarily put a light solid and then a dark solid underneath. Where **Feather edge** is available, start at zero and soften just the stepped outline. A wide translucent band means too much feather.

![Detail lost at high strength and halo caused by excess feather](./assets/edges.svg)

![Illustrated green-screen source and keyed result](./assets/before-after.png)
