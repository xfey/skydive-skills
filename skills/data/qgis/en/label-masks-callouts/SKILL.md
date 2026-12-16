---
name: qgis-label-masks-callouts
title: "Text buffers, selective masks and label callouts"
description: "Separate text from underlying symbols by painting a halo, suppressing chosen strokes or moving the label."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Buffer", "Mask", "Callouts", "Draw text buffer", "Enable mask"]
sources:
  - title: "QGIS 3.44 · Label settings"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/style_library/label_settings.html#mask-tab"
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#masks-properties"
---

# Text buffers, selective masks and label callouts

A buffer paints around glyphs. A mask suppresses selected symbol components and leaves other layers visible.

1. In **F7 → Labels → Buffer** enable **Draw text buffer**. Set a contrasting color, size and opacity. Millimeters keep the halo width stable in print.

2. Under **Mask** check **Enable mask** and choose the clearance. Select the symbol layers to suppress, for example only the casing of a multilayer line.

![Three ways to clear label space](./assets/controls.svg)

3. On the target layer **Layer Properties → Masks** pairs label mask sources with **Masked symbol layers**. Select both sides so other strokes continue behind the text.

4. For a displaced label enable **Callouts → Draw callouts**. Choose **Simple lines**, set the minimum length and endpoint offsets, then increase placement distance or move the label to expose the leader.
