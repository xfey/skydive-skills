---
name: bambu-studio-step-import
title: "STEP tessellation and assembly positions"
description: "Balance chord error and triangle count when converting CAD surfaces for slicing."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: [".step", ".stp", "Linear Deflection", "Angle Deflection", "Preferences"]
sources:
  - title: "Bambu Lab Wiki · STEP Format"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/step"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# STEP tessellation and assembly positions

Drop a **.step** or **.stp** file into **Prepare**. Studio converts the CAD surfaces into a triangle mesh before slicing.

- Reduce **Linear Deflection** to tighten the allowed distance between a curve and its chord. Broad arcs can need refinement even when they look flat.

- Reduce **Angle Deflection** to limit angular change between segments. This adds facets around tight bends and increases memory use.

![Coarse facets / Finer deflection](./assets/controls.svg)

- Inspect a round rim from above. If visible chords remain in the mesh, reimport at finer settings. Reducing layer height only refines Z sampling.

- For an assembly, switch to the assembly view to see original part relationships after spreading objects across plates. Restore the import dialog in **Preferences** if hidden.
