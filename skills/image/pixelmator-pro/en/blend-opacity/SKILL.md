---
name: pixelmator-pro-blend-opacity
title: "Blend modes, layer opacity and fill opacity"
description: "Control how two layers mix and fade a fill independently of its outline."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Blend Mode", "Opacity", "Fill"]
sources:
  - title: "Change the blend mode of a layer in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix4a1f5998b/mac"
  - title: "Fill a layer with a color or gradient in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix38ba7f0c9/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Blend modes, layer opacity and fill opacity

1. Select the upper layer. At the top of **Layers**, open **Blend Mode** beside **Opacity**. **Normal** covers lower pixels according to the upper layer’s transparency.

2. With **Style** (`S`) active, hold ⇧ and press + or − to cycle modes. Press `5` for 50% opacity, `0` for 100% or `00` for 0%.

3. **Multiply** darkens and white is neutral. **Screen** lightens and black is neutral. For normalized channel values a and b, the results are ab and 1 − (1 − a)(1 − b).

![Multiply / Screen / Difference](./assets/diagram.svg)

4. **Overlay** adds contrast around middle gray. **Soft Light** gives a gentler tint. Swap layer order to change which tones drive the contrast.

5. **Difference** displays identical opaque pixels as black at full opacity. Bright double edges can indicate a registration offset.

6. To fade just one fill, use `Style > Fill > Opacity`. Its pop-up changes that fill’s blend mode. The Layers slider fades the entire styled layer, including strokes.
