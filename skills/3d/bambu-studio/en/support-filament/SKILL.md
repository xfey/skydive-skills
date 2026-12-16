---
name: bambu-studio-support-filament
title: "Dedicated support interface filament"
description: "Assign a release material only to contact layers and control zero-gap support."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Support", "Support filament", "Support/raft base", "Support/raft interface", "Support for PLA", "Top Z distance"]
sources:
  - title: "Bambu Lab Wiki · Support"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/support"
  - title: "Bambu Lab Wiki · Printing guide for using PLA Basic and PETG HF/PETG Basic for support"
    url: "https://wiki.bambulab.com/en/filament-acc/filament/h2d-pla-and-petg-mutual-support"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Dedicated support interface filament

**Prepare → Process → Support → Support filament**. Add the model and compatible interface filaments to the project and enable support.

- Keep **Support/raft base** on the model material and assign **Support/raft interface** to the second filament. This limits material changes to contact layers.

- For PLA use a compatible **Support for PLA** profile. On supported setups PLA Basic and PETG can serve as each other’s interface because they bond weakly.

![Same material · gap / Release layer · 0 mm](./assets/controls.svg)

- For a validated release pair accept the recommended changes or set **Top Z distance** to **0 mm** with nonzero **Top interface layers**. Retain separation for ordinary same-material supports.

- Check **Preview → Filament** for a continuous contact sheet. On shared nozzles allow adequate flushing in both directions to keep release material out of structural layers.
