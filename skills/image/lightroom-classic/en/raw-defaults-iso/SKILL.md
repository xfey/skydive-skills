---
name: lightroom-classic-raw-defaults-iso
title: "Raw Defaults and ISO adaptive presets"
description: "Raw Defaults selects a baseline by camera, and ISO adaptive presets interpolate correction strength between samples."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Raw Defaults", "ISO adaptive", "Presets", "Noise Reduction"]
sources:
  - title: "Set up raw defaults"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/help/raw-defaults.html"
  - title: "Apply Presets in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/apply-presets.html"
---

# Raw Defaults and ISO adaptive presets

**Lightroom Classic > Preferences** (Windows **Edit > Preferences**) **> Presets > Raw Defaults** offers Adobe Default, Camera Settings or a preset. Camera Settings falls back to Adobe Default if unmatched.

1. In Develop (**D**) edit at least two raws at different ISOs from one body. Set manual luminance noise reduction separately for each sample.

2. Select both, click **Presets > + > Create Preset**, check only ISO-dependent settings and enable **Create ISO adaptive preset**. Equal ISO values leave this unavailable.

![ISO 400 · 0 · ISO 800 · 5 · ISO 1600 · 10](./assets/controls.svg)

3. With 0 at ISO 400 and 10 at ISO 1600, ISO 800 gets 5. The midpoint is measured in exposure stops.

4. Back in Raw Defaults, enable **Override master setting for specific cameras**, choose the model or serial number, select the preset and click **Create Default**. Existing edits remain until reset.
