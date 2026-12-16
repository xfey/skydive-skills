---
name: bambu-studio-layer-events
title: "Pause and change filament at a layer"
description: "Place a manual intervention or an automatic material switch before the chosen layer."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Slice plate", "Preview", "right Z slider", "Add Pause", "Change Filament", "Delete Pause"]
sources:
  - title: "Bambu Lab Wiki · View slicing information"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/view-slicing-information"
  - title: "BambuStudio · IMSlider.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/IMSlider.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Pause and change filament at a layer

**Slice plate → Preview → right Z slider**. Move the upper handle to the first layer that should print after the event. Right-click its **+** marker to open the layer menu.

- **Add Pause** stops at the beginning of that layer. To insert a magnet under a roof starting at layer 31, pause at 31 after inspecting the open pocket on 30.

- During the pause, seat the insert below the next path or complete a manual filament swap with the printer’s load controls. Resume once the path is clear.

![Pause before closure / Change at first new layer](./assets/controls.svg)

- For an automatic layer switch, add the destination filament in Prepare, reslice, then choose **Change Filament** and its number. Map both materials for a compatible feeder.

- Use **Delete Pause** or edit the existing marker to correct the layer. Reslice when prompted and inspect the marker and **Filament** colors before output.
