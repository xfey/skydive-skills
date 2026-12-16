---
name: davinci-resolve-skin-tone-outside-node
title: "Separate skin from the background with an Outside Node"
description: "Refine a skin matte, judge hue on the vectorscope and cool the surroundings with the inverse key."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [skin tone, HSL, vectorscope, Outside Node, qualifier]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 127, 137 · Scopes and Qualifiers"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Darren Mostyn · Reading scopes"
    url: "https://www.youtube.com/watch?v=6m3AR-hNsSw"
---

# Separate skin from the background with an Outside Node

Balance the shot first. The skin indicator gives a hue direction. Lighting and complexion determine how close the trace should fall.

1. On `Color`, add a node with **Option+S** (Windows **Alt+S**). In `Qualifier > HSL`, drag across a cheek from light into shade. Use the + eyedropper to add missing tones.
2. Enable `Highlight` with **Shift+Cmd+H** (Windows **Shift+Ctrl+H**), then `Highlight B/W`. Narrow Hue to reject wood. Under `Matte Finesse`, raise `Clean Black` for stray specks and `Clean White` for tiny holes.
3. Return to color Highlight. In `Scopes > Vectorscope` open settings and enable `Show Skin Tone Indicator`. Sample the cheek on `Curves > Hue Vs Hue`. Nudge the center point up or down to reduce the cast.

![Skin trace angle shows hue and distance shows saturation](./assets/scope.svg)

4. Turn off Highlight. With the skin node selected, press **Option+O** (Windows **Alt+O**) for `Add Outside Node`. Nudge its `Gamma` wheel toward cyan. The blue key link inverts the selection automatically.
5. If lips or ears turn cyan, expand the original key. An extra tracked window on the skin node can exclude a similarly colored wall.

![RGB passes forward while the blue matte controls the inverse correction](./assets/outside.svg)
