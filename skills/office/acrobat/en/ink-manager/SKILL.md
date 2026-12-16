---
name: acrobat-ink-manager
title: "Ink Manager aliases and process separations"
description: "Consolidate duplicate spot plates or simulate process conversion without confusing mappings with saved edits."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Ink Manager", "Ink Alias", "Spot colors", "Separations"]
sources:
  - title: "Preview output (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/previewing-output-acrobat-pro.html"
  - title: "Print color separations in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/print-documents/color-print-quality/print-color-separations.html"
---

# Ink Manager aliases and process separations

Consolidate duplicate spot plates or simulate process conversion without confusing mappings with saved edits.

1. Open `All tools > Use print production > Output preview > Ink Manager`. Inspect the spot list after the four process inks. Similar-looking swatches with different ink names can generate separate plates.

2. To consolidate two names, select the redundant ink and set **Ink Alias** to the intended ink. Toggle that separation in **Output Preview** to confirm both sets of objects follow the same plate.

![Spot A → Plate A · Spot A2 → Alias → A · Spot B → Process → CMYK](./assets/ink-manager.svg)

3. Click a spot’s ink-type icon for individual conversion to process or choose **All Spots to Process** for a four-color job. Keep varnish, white and cutting plates separate when they drive distinct operations.

4. Preview remapping lasts while the dialog is open. For separations use `⌘P` (Windows `Ctrl+P`) > **Advanced > Output > Ink Manager**. Deselecting a plate suppresses its output, while aliasing routes its marks elsewhere.
