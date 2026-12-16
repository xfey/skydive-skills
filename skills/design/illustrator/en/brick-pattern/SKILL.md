---
name: illustrator-brick-pattern
title: "Pattern Options: brick offsets, overlap and independent scaling"
description: "Pattern Options define the repeat interval and stacking order, while Scale can resize only the pattern fill."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Pattern Options, Brick by Row, seamless, swatches]
sources:
  - title: "Create and apply patterns"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-patterns/create-patterns.html"
  - title: "Edit patterns"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-patterns/edit-patterns.html"
  - title: "Scale objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/scale-objects.html"
---

# Pattern Options: brick offsets, overlap and independent scaling

Tile width and height set the repeat period. Artwork may extend beyond the tile and overlap adjacent copies.

1. **Set boundaries.** Select the source and choose `Object > Pattern > Make`. In **Pattern Options**, disable **Size Tile to Art** to enter **Width** and **Height** independently of the artwork.
2. **Choose Tile Type.** **Brick by Row** shifts successive rows by width × **Brick Offset**. At 120 × 80 px, 1/2 shifts by 60 px. **Brick by Column** uses height instead, giving 40 px vertically.

![Brick by Row at 1/2 offset · Tile bounds · 120 × 80 px · Alternate rows shift by 60 px](./assets/setup.svg)

3. **Resolve overlaps.** Move artwork across a tile edge. **Overlap** chooses which side paints in front. **Copies** changes the preview area only.
4. **Edit the swatch.** Click **Done** and apply the swatch to a fill. Double-click the swatch to update all uses. Choose **Save a Copy** to keep a separate variation.
5. **Scale the fill.** Double-click **Scale (S)** or choose `Object > Transform > Scale`. Clear **Transform Objects** and enable **Transform Patterns**. At 70%, the repeat becomes **84 × 56 px** with the outline unchanged.

![Transform Patterns only · 100% · 120 × 80 px · 70% · 84 × 56 px](./assets/result.svg)
