---
name: illustrator-brick-pattern
title: "Build a half-brick repeat for wrapping paper"
description: "Set a fixed repeat, control edge overlap and resize the pattern independently of the package."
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

# Build a half-brick repeat for wrapping paper

Offset alternate rows by half a tile to break up rigid columns in a leaf print.

1. Select one leaf sprig and choose `Object > Pattern > Make`. In **Pattern Options** clear **Size Tile to Art** so editing the sprig leaves the repeat interval fixed.
2. Set **Tile Type > Brick by Row**, **Brick Offset 1/2**, **Width 120 px**, **Height 80 px**. The next row shifts horizontally by **60 px**.

![A fixed 120 × 80 px repeat · Tile boundary and motif · Alternate rows shift by 60 px](./assets/setup.svg)

3. Preview **5 × 5** copies. Move a tip across the tile boundary and adjust **Overlap** to bring the desired leaf forward. The preview generates its opposite-edge copy.
4. Click **Done** and apply the swatch to the package outline. Double-click the swatch to change all linked fills or use **Save a Copy** for a variation.
5. Choose `Object > Transform > Scale`. Clear **Transform Objects**, enable **Transform Patterns** and set **Uniform 70%**. The repeat becomes **84 × 56 px**.

![Scale only the printed pattern · 100% · 120 × 80 px · 70% · 84 × 56 px](./assets/result.svg)
