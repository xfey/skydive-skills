---
name: fl-studio-layer-split
title: "Layer children and Split by channel"
description: "Distribute one score across instruments or separate existing parts into independent patterns."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Layer", "Set children", "Split by channel"]
sources:
  - title: "Image-Line · Channel Settings - Layer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_layer.htm"
  - title: "Image-Line · Patterns menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_patterns.htm"
---

# Layer children and Split by channel

1. Choose `Add > Layer`. Leave its panel open and right-click the desired child selectors in the Channel Rack (**F6**). Click `Set children` on Layer to store the selection.

2. Click `Show children` to recall membership. Enter notes on Layer’s Piano Roll to drive those channels. Notes placed directly on a child bypass Layer’s level adjustments.

3. Enable Random to pick one child per note. Enable Crossfade and turn Fade to blend adjacent children. Child instruments keep their own Mixer outputs.

![Layer → One score, all voices · Random → One child per note · Split by channel → Separate patterns](./assets/diagram.svg)

4. `Split children` assigns one key per child starting at Layer’s root key and adjusts child roots to preserve playback pitch.

5. For existing parts choose `Patterns > Split by channel`. Each active Channel’s score becomes a named pattern. Layer-triggered children with no score have no independent notes to extract.

6. To recombine parts, align the resulting Pattern Clips vertically at the same start, select them and choose `Playlist menu > Edit > Merge selected clips`.
