---
name: fl-studio-patcher-parallel
title: "Patcher parallel effects and dry paths"
description: "Branch audio through separate effects and sum it once with a controllable dry path."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Patcher", "Parallel effects", "Dry and wet"]
sources:
  - title: "Image-Line · Patcher"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Patcher.htm"
  - title: "Image-Line · Effects Slots"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_plugin.htm"
---

# Patcher parallel effects and dry paths

1. In the Mixer (**F9**) load Patcher into an effect slot and open Map. From FL Studio supplies incoming audio on the left. To FL Studio receives the result on the right.

2. Right-click empty space > `Add plugin`. Connect yellow audio ports by dragging from an output dot to an input. Green ports carry notes and events, red ports carry parameter values.

3. Create a direct yellow path from input to output for dry sound. Branch from that same input through the effect and connect its output to To FL Studio.

![Series → A feeds B · Parallel → Dry + wet · Two effects → One output](./assets/diagram.svg)

4. Set the parallel effect fully wet to avoid another dry copy. Drag the arrow in the middle of a cable vertically or add Fruity Balance on a branch for independent gain.

5. For serial processing connect A’s output to B’s input and remove any A-to-output bypass. Keep the Mixer slot Mix full when Patcher already blends dry and wet.
