---
name: illustrator-appearance-depth
title: "Stack two borders and a live shadow on one badge"
description: "Order fills and strokes in Appearance, then target Transform copies to the shadow fill alone."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Appearance, Transform, multiple strokes, graphic styles]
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

# Stack two borders and a live shadow on one badge

A badge with a 2 pt cream rim and a 3 pt dark keyline can still have a single editable outline.

1. Select the closed path. In `Window > Appearance` place the orange **Fill** above a centered **4 pt** cream **Stroke**. The fill covers the inner half.
2. Click **Add New Stroke**, set it to dark blue **10 pt**, and drag it below the cream stroke. The exposed outer band is (10 − 4) ÷ 2 = **3 pt**.

![Centered strokes behind a fill · Front to back · 2 pt cream + 3 pt blue](./assets/setup.svg)

3. Choose **Add New Fill**, set it to teal and drag it to the bottom. Select that fill row before choosing `Effect > Distort & Transform > Transform`.
4. Set **Move** to **1 pt** horizontally and vertically, **Copies 10**, scale **100%**. Preview the direction and reverse the vertical sign if the shadow rises.
5. The **Transform** link should sit under the teal fill. Click it to change depth. Drag the badge into `Window > Graphic Styles` to reuse the stack.

![Transform only the back fill · Offset per copy × 10 · One editable outline](./assets/result.svg)
