---
name: bambu-studio-ironing
title: "Ironing scope, flow and pass spacing"
description: "Smooth exposed horizontal faces while controlling material buildup and extra time."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Quality", "Ironing", "Ironing Type", "Top surfaces", "Topmost surface", "All solid layer"]
sources:
  - title: "Bambu Lab Wiki · Ironing"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/parameter/ironing"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Ironing scope, flow and pass spacing

**Prepare → Process → Quality → Ironing → Ironing Type** adds closely spaced finishing passes with a small extrusion over solid areas.

- **Top surfaces** includes exposed terraces at several levels. **Topmost surface** restricts finishing to the highest top. **All solid layer** adds internal passes too.

- Choose **Ironing Pattern** and **Ironing line spacing**. Halving spacing roughly doubles the number of parallel traversals over the same width.

![Top surfaces / Topmost surface](./assets/controls.svg)

- Increase **Ironing flow** slightly for unfilled grooves. Reduce it if ridges collect at the ends. **Ironing inset** keeps the pass farther from the edge.

- Set **Ironing speed** independently of top surface speed. In **Preview → Line Type**, isolate **Ironing** to see which terraces receive the extra pass.
