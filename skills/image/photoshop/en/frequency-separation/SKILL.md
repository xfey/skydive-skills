---
name: photoshop-frequency-separation
title: "Frequency separation for 8-bit and 16-bit portraits"
description: "Reconstruct a portrait with Apply Image and Linear Light so tone and pore texture can be retouched independently."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [frequency separation, Apply Image, Linear Light, skin, retouching]
sources:
  - title: "Blend channels in Photoshop on desktop"
    url: "https://helpx.adobe.com/photoshop/using/channel-calculations.html"
  - title: "Blending mode descriptions in Photoshop"
    url: "https://helpx.adobe.com/photoshop/using/blending-modes.html"
  - title: "The Ultimate Guide To The Frequency Separation Technique | Fstoppers"
    url: "https://fstoppers.com/post-production/ultimate-guide-frequency-separation-technique-8699"
  - title: "人物磨皮，用高低频给人物进行磨皮 - 磨皮教程 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2023/150420.html"
---

# Frequency separation for 8-bit and 16-bit portraits

Check the RGB document depth in `Image > Mode`. The source for Apply Image is the blurred layer. The target must still contain the untouched portrait.

1. Duplicate the portrait pixel layer twice with **Cmd+J** (Windows **Ctrl+J**). Name the middle copy **Low** and the top copy **High**. Hide High.
2. On Low use `Filter > Blur > Gaussian Blur`. At 100% zoom increase **Radius** until pores just disappear but the nose and lip edges remain distinct. Try **4–10 px** on a 4000 px portrait.
3. Show High, select its pixel thumbnail and choose `Image > Apply Image`. Use the same document, **Layer** set to **Low**, **Channel** set to **RGB**, **Opacity 100%**, **Mask** off. Choose one row.

| Bits/Channel | Invert | Blending | Scale | Offset |
| --- | --- | --- | --- | --- |
| 8 | Off | Subtract | 2 | 128 |
| 16 | On | Add | 2 | 0 |

![The two Apply Image calculations with the original as target and blurred copy as source](./assets/formulas.svg)

4. Set High to **Linear Light**, **Opacity** and **Fill** both 100%. Group High and Low with **Cmd+G** (Windows **Ctrl+G**). Toggling the group should leave the portrait visually unchanged.
5. For color patches, paint sampled neighboring tones on a blank **Normal** layer between High and Low at **2–5% Flow**. For stray pores, use **Clone Stamp (S)** on High with **Sample > Current Layer**. **Option-click** (Windows **Alt-click**) nearby texture of the same size.

![Texture, local paint, blurred color and original in layer order](./assets/stack.svg)
