---
name: fl-studio-pre-fader
title: "Pre-fader sends with Fruity Send"
description: "Tap a specific effects slot and control dry pass-through independently of the send."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Fruity Send", "Pre-fader", "Post-fader"]
sources:
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
  - title: "Image-Line · Fruity Send - Effect Plugin"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Send.htm"
---

# Pre-fader sends with Fruity Send

1. In the Mixer (**F9**) the normal routing arrow takes audio after the source fader. Lowering that fader also lowers its sends.

2. Select the source, right-click the target arrow > `Sidechain to this track`. This exposes the destination while keeping the regular post-fader contribution at zero.

3. On the source insert load `Fruity Send` into slot 1 for unprocessed input or after the last effect you want to include. Effects below this slot act only on the continuing signal.

![Post-fader → FX → Fader → Send · Pre-fader → Separate send level · Dry at zero → Send only](./assets/diagram.svg)

4. Right-click Send to and select the linked track. Set Volume and Pan in Fruity Send. The source fader can now change without moving this send level.

5. Raise Dry to 100% to keep the original path. At its default zero the plugin passes no dry signal to lower slots. For multiple taps leave earlier Dry knobs full.
