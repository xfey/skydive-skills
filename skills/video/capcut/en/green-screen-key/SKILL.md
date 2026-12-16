---
name: capcut-green-screen-key
title: "Chroma key sampling, intensity and edge refinement"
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

# Chroma key sampling, intensity and edge refinement

A rough mask limits the area evaluated by the key. Excluding uneven outer regions lets a narrower color range clear the background.

1. Place the keyed footage above the replacement. Use `Video > Mask > Rectangle` on the upper layer to enclose the full motion range. Animate the mask if needed.
2. Under `Video > Remove BG > Chroma key` (older builds use **Cutout**), use the color picker on a representative midtone near the subject. Avoid highlights and reflected color on the subject.

![Mask limits and representative versus outlier samples](./assets/sample.svg)

3. Raise **Intensity** (**Strength** in some builds) until the background clears. If foreground detail disappears first, lower the value and sample the residual background color. Adjust **Shadow** in small steps for a dark rim.
4. Temporarily put a light solid and then a dark solid underneath. Where **Feather edge** is available, start at zero and soften just the stepped outline. A wide translucent band means too much feather.

![Detail lost at high strength and halo caused by excess feather](./assets/edges.svg)

![Illustrated green-screen source and keyed result](./assets/before-after.png)
