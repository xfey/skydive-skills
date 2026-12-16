---
name: indesign-effects-transparency
title: "Effects targets, group blending and transparency space"
description: "Scope transparency to frame components and choose how groups interact with the backdrop."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Effects", "Opacity", "Isolate Blending", "Transparency Blend Space"]
sources:
  - title: "Apply opacity and transparency effects"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/advanced-color-techniques/apply-opacity-and-transparency-effects.html"
  - title: "Control blending with isolation and knockouts"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/advanced-color-techniques/control-blending-with-isolation-and-knockouts.html"
  - title: "Transparency effects options and settings"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/advanced-color-techniques/transparency-effects-options-and-settings.html"
---

# Effects targets, group blending and transparency space

The highlighted row in Effects determines which part receives opacity, blend mode or an effect.

1. **Scope.** Select the frame and open `Window > Effects`. Object affects the whole frame. Stroke, Fill and Text isolate individual components. A 40% fill can leave both text and stroke fully opaque.

2. **Effects.** Select the target row, then choose a shadow or feather from **fx**. Double-click the fx icon to edit. Drag the icon to another target to move effects or `⌥`‑drag (`Alt`‑drag) to copy.

![Object · 40% · Text, stroke and fill all fade · Fill · 40% · Text and stroke stay opaque](./assets/effects-transparency.svg)

3. **Groups.** Group the objects and show panel options. Isolate Blending confines member blend modes to the group. Knockout Group prevents underlying members from showing through each other in overlaps.

4. **Space.** In `Edit > Transparency Blend Space` choose Document CMYK for process print or Document RGB for RGB output. This changes blending calculations on transparent spreads. PDF color conversion is configured separately.
