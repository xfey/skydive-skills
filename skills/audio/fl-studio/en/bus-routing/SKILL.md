---
name: fl-studio-bus-routing
title: "Mixer sends, sidechains and submixes"
description: "Retain a parallel send, replace a direct Master path or feed a detector only."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Submix", "Sidechain", "Send", "Bus"]
sources:
  - title: "Image-Line · Mixer Explained"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer.htm"
  - title: "Image-Line · Mixer Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_mixermenu.htm"
---

# Mixer sends, sidechains and submixes

1. In the Mixer (**F9**) select the source insert. Right-click the routing arrow below the destination fader. Cables now describe routes from the selected source.

2. `Route to this track` adds an audible send and keeps the direct Master path. Turn the destination send knob to mix into a fully wet return.

3. `Route to this track only` sends through the destination and removes the direct Master feed. Leave the bus connected to Master to avoid silence.

![Route → Direct + send · Route only → Bus → Master · Sidechain → Detector input](./assets/diagram.svg)

4. For several inputs select the source strips together, right-click the bus header and choose `Track routing > Create submix`. Its fader and effects process the sum.

5. `Sidechain to this track` makes a link at zero audible send. A plugin can still read the source. Raising the send knob adds an audible copy alongside that sidechain.
