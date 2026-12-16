---
name: illustrator-appearance-depth
title: "Appearance panel: stacked strokes and per-fill Transform effects"
description: "Appearance controls paint order, visible stroke widths and which fill receives a live Transform effect."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Appearance, Transform, multiple strokes, multiple fills, Graphic Styles]
sources:
  - title: "Create multiple fills and strokes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/learn-painting-basics/create-multiple-fills-and-strokes.html"
  - title: "Edit appearance attributes"
    url: "https://helpx.adobe.com/illustrator/desktop/special-effects-styles/apply-graphic-styles/edit-appearance-attributes.html"
  - title: "Distort and transform effects in Illustrator"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/distort-and-transform-effects-in-illustrator.html"
  - title: "Set graphic appearance styles"
    url: "https://helpx.adobe.com/illustrator/desktop/special-effects-styles/apply-graphic-styles/apply-graphic-styles.html"
---

# Appearance panel: stacked strokes and per-fill Transform effects

Illustrator paints the top row in front. A single path can carry several borders and offset copies.

1. **Stack strokes.** Select a closed path and open `Window > Appearance` (**Shift+F6**). Choose **Add New Stroke**. Drag the wider centered stroke below the narrower one and the opaque fill above both.
2. **Calculate the bands.** The fill covers the inner halves. With 4 pt over 10 pt, the first band is 4 ÷ 2 = **2 pt** and the second is (10 − 4) ÷ 2 = **3 pt**.

![Centered strokes behind a fill · Front to back · 2 pt cream + 3 pt blue](./assets/setup.svg)

3. **Target a fill.** Choose **Add New Fill**, drag it to the bottom and select its row. Apply `Effect > Distort & Transform > Transform`. Targeting the object instead repeats the whole stack.
4. **Calculate displacement.** At 100% scale and 0° rotation, final displacement on each axis equals **Move × Copies**. Ten copies at 1 pt per axis end 10 pt away on each axis.
5. **Revise or reuse.** Click the indented **Transform** link to edit it. Drag the object into `Window > Graphic Styles` to reuse the stack. `Object > Expand Appearance` converts the effect into separate artwork.

![Transform only the back fill · Offset per copy × 10 · One editable outline](./assets/result.svg)
