---
name: obs-studio-crop-pad
title: "Item cropping and source padding"
description: "Trim one placement with handles or change a shared source’s dimensions with a filter."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Crop", "Crop/Pad", "Relative"]
sources:
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/kb/keyboard-shortcuts"
  - title: "Crop/Pad Filter"
    url: "https://obsproject.com/kb/crop-pad-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Item cropping and source padding

A scene-item crop follows that placement. A source filter changes the image supplied to every placement and later effect.

1. Select an unlocked item. **Option+Drag** a handle inward (**Alt+Drag** on Windows/Linux). A green edge marks the crop. Drag it back out to reveal pixels.

2. **Shift+Drag** stretches instead. Use **⌘E** (**Ctrl+E**) and `Crop` for exact edge amounts in source pixels before item scaling.

3. For a shared crop right-click the source, open `Filters` and add `Crop/Pad` under `Effect Filters`. Keep `Relative` checked for four edge amounts.

![Trimming or padding 20 pixels on each side changes width from 200 to 160 or 240](./assets/diagram.svg)

4. Positive values trim. Negative values pad with transparency. Output width = input width − left − right, so −20 on both sides adds 40 pixels.

5. Clear `Relative` to specify `Left`, `Top`, `Width` and `Height` for a fixed rectangle. Put it before a mask when the mask should fit the cropped frame.
