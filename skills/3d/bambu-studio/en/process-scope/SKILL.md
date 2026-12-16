---
name: bambu-studio-process-scope
title: "Global process and object overrides"
description: "Apply shared defaults, edit several objects and trace an unexpected local value."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Objects", "Strength", "Wall loops", "Sparse infill density", "Plate Settings"]
sources:
  - title: "Bambu Lab Wiki · Set Parameters for Multiple Objects"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/set-parameters-for-selected-objects"
  - title: "Bambu Lab Wiki · Object List"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/object-list"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Global process and object overrides

**Prepare → Process → Global** sets shared slicing parameters. Turn on **Advanced** to expose detailed controls and choose the process preset for the active nozzle.

- Switch to **Objects** and select a parent row. A change to **Strength → Wall loops** now applies to that object. Unchanged settings still inherit global values.

- Select multiple object rows to edit their common fields together. Expand a parent and select a part or modifier to narrow the scope further.

![Global · 15% / Override · 40%](./assets/controls.svg)

- A 40% **Sparse infill density** override stays at 40% if the global density moves from 15% to 20%. Reset that field on the child to resume inheritance.

- For a discrepancy across plates, also inspect **Plate Settings** for print sequence or bed type. Reslice the affected plate after scope changes.
