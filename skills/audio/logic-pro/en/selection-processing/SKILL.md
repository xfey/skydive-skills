---
name: logic-pro-selection-processing
title: "Selection-Based Processing and alternate takes"
description: "Render effects on a marquee range using two plug-in chains and keep the unprocessed take available."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Selection-Based Processing", "Marquee", "Audio FX"]
sources:
  - title: "Apple · Logic Pro · Use selection-based processing"
    url: "https://support.apple.com/guide/logicpro/use-selection-based-processing-lgcp58245be1/mac"
  - title: "Apple · Logic Pro · Select parts of regions"
    url: "https://support.apple.com/guide/logicpro/select-parts-of-regions-lgcpf7c0ae21/mac"
---

# Selection-Based Processing and alternate takes

Selection-Based Processing prints effects into audio over the chosen range, independent of live track inserts.

1. Drag the Marquee tool across audio or select whole regions. Press **⌥⇧P** to open Selection-Based Processing.

2. Load effects in chain A from top to bottom. Build a second chain in B and switch between A and B to choose which chain to apply.

3. Use **⌥⇧Space** to preview the selection. Under `Gain`, choose `No Change` to retain the processed level or `Loudness Compensation` to match perceived loudness.

![Processing alternatives](./assets/diagram.svg)

4. Enable `Split at Marquee Borders` for a separate region at the selection edges. `Create New Take` keeps the processed audio alongside the original in a take folder.

5. Include the audio tail for a delay or reverb that extends beyond the end. Click `Apply`. **⌃⌥P** repeats the last processing on another selection.
