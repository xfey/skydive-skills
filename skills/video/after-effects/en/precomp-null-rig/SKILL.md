---
name: after-effects-precomp-null-rig
title: "Precomps and nulls — parenting and reusable sources"
description: "Separate nested animation from parent transforms and choose shared or independent precomp sources."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Pre-compose, Null Object, Parent & Link, source replacement, nesting, pivot]
sources:
  - title: "Precomposing, nesting, and pre-rendering After Effects compositions"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
  - title: "Adjust layer properties in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/layer-properties/layer-properties.html"
  - title: "School of Motion • A Guide to Precomposing in After Effects"
    url: "https://schoolofmotion.com/blog/precomposing-in-after-effects"
---

# Precomps and nulls — parenting and reusable sources

Pre-compose groups layers and timing into a reusable source. A null supplies a separate transform origin in the containing composition.

1. Select layers and press **Shift+Cmd+C** (Windows **Shift+Ctrl+C**) for `Layer > Pre-compose`. Choose **Move all attributes into the new composition**. For a single eligible layer, **Leave all attributes in** retains its effects and transforms in the current comp.

2. In the outer comp choose `Layer > New > Null Object` with **Shift+Option+Cmd+Y** (Windows **Shift+Alt+Ctrl+Y**). Use **Position (P)** to put the null’s anchor at the desired pivot before parenting.

3. Drag the precomp’s **Parent & Link** pick whip to the null to preserve placement. Hold **Shift** to snap instead. Parent **Scale (S)** and **Rotation (R)** affect children. Set **Opacity (T)** on the precomp itself.

![Outer null controls the precomp while nested layers retain their timing](./assets/hierarchy.svg)

4. Use **Cmd+D** (Windows **Ctrl+D**) in the **Timeline** for another instance referencing the same source. Duplicate in **Project** for a separately editable composition. Deeper nested sources remain shared unless duplicated too.

5. Select the instance to change. **Option-drag** (Windows **Alt-drag**) the duplicate from **Project** onto that layer to replace its source while retaining parenting, effects and keyframes.

![Timeline duplicates share a source while Project duplicates can diverge](./assets/sources.svg)
