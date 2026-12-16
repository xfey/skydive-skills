---
name: photoshop-luminosity-masks
title: "Build Lights, Darks and Midtones masks in Channels"
description: "Intersect grayscale selections to isolate highlights and shadows, then subtract both from the full frame for midtones."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [luminosity masks, Channels, alpha channels, intersection, Curves]
sources:
  - title: "Create and save alpha channel masks in Photoshop on desktop"
    url: "https://helpx.adobe.com/photoshop/using/saving-selections-alpha-channel-masks.html"
  - title: "Luminosity Masks—Different Masks for Different Tones"
    url: "https://goodlight.us/writing/luminositymasks/luminositymasks-5.html"
  - title: "How To Create Your Own Luminosity Masks - Shutter...Evolve"
    url: "https://www.shutterevolve.com/create-luminosity-masks/"
---

# Build Lights, Darks and Midtones masks in Channels

In a mask, white applies the entire adjustment, black blocks it and gray applies a fraction. Save each selection with `Select > Save Selection`, choosing **Channel > New** and entering the indicated name.

1. Open `Window > Channels`. **Cmd-click** (Windows **Ctrl-click**) the **RGB thumbnail**. Save as **L1**. With L1 still selected, **Shift+Option+Cmd-click** (Windows **Shift+Alt+Ctrl-click**) the L1 thumbnail to intersect it with itself. Save as **L2**. A 50% selection becomes 25%.
2. Reload L1 with **Cmd-click** (Windows **Ctrl-click**). Use `Select > Inverse`, **Shift+Cmd+I** (Windows **Shift+Ctrl+I**), and save as **D1**. Intersect with D1 as above and save **D2**.

![The shadow and highlight masks narrow as each selection intersects itself](./assets/intersections.svg)

3. Select all with **Cmd+A** (Windows **Ctrl+A**). **Option+Cmd-click** (Windows **Alt+Ctrl-click**) L2, then repeat on D2 to subtract both. Save as **M2**. Subtract L1 and D1 from a fresh full selection for a weaker **M1**. Accept the warning if no pixel exceeds 50% coverage. Gray values still work.
4. Click RGB, then **Cmd-click** (Windows **Ctrl-click**) M2. In Layers choose `Layer > New Adjustment Layer > Curves`. The selection becomes the mask. Try **128→145** to lift the midtones while protecting both ends.

![Midtone masks formed by subtracting the first or second pair from white](./assets/midtones.svg)
