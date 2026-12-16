---
name: davinci-resolve-key-mixer-mattes
title: "Key Mixer matte union, subtraction and intersection"
description: "Combine independent blue key outputs and use the result to restrict a single RGB correction."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Key Mixer", "Key Input", "Qualifier", "Matte", "Invert"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3356–3362"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3356"
---

# Key Mixer matte union, subtraction and intersection

The Key Mixer combines mattes. Its output determines where a downstream corrector applies its grade. The main picture travels on a separate green connection.

1. On Color (**Shift+6**), right-click empty node space → `Add Node > Key Mixer`. Feed two separate correctors A and B from the same green source. Build a key on each using a Qualifier or Window.

2. Connect the blue outputs of A and B to mixer inputs 1 and 2. Wire the mixer’s blue output to the target corrector’s blue input. Keep that corrector in the main RGB path.

3. Double-click the mixer and open `Key`. The input links add their selections by default. Each input has independent Gain and Offset.

![Default key union, inverted matte subtraction and matte intersection](./assets/diagram.svg)

4. On Input Link 2 enable `Key Input Matte` alone to keep only the intersection. Enable `Invert` as well to remove B from A.

5. For B minus A restore input 2 and apply both switches to input 1. Select the receiving corrector and choose `Highlight B/W` to inspect the combined key.
