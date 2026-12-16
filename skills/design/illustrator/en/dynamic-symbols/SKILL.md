---
name: illustrator-dynamic-symbols
title: "Build a family of color variants with Dynamic Symbols"
description: "Override colors on individual instances while sharing geometry across an icon family."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Dynamic Symbols, instances, overrides, icons]
sources:
  - title: "Create and place symbols"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/create-and-place-symbols.html"
  - title: "Symbols panel options"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/symbols-panel-options.html"
  - title: "Edit symbols"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/traces-mockups-symbols/edit-symbols.html"
---

# Build a family of color variants with Dynamic Symbols

Keep a map pin and its inset disk as two paths. The pin silhouette is shared while the inset color identifies a category.

1. Select both filled paths and drag them into `Window > Symbols`. In **Symbol Options** name the design **Pin** and choose **Symbol Type > Dynamic Symbol**.
2. Drag the symbol thumbnail onto the artboard twice. Together with the original instance you now have three linked pins.

![Use one definition three times · Two paths in the master · Three linked instances](./assets/setup.svg)

3. Deselect all, then use **Direct Selection (A)** to click the disk inside the second instance. Apply a new fill. Repeat on the third instance with another color.
4. Double-click the **Pin** thumbnail in **Symbols**. Lengthen the bottom point of the shared outline, then press **Esc**. All three tips change and the local disk colors remain.
5. For a one-off geometry change, select just that instance with **V** and choose **Break Link to Symbol**. It no longer receives master edits.

![Separate local and shared edits · Override the disk fills · Lengthen all tips in the master](./assets/result.svg)
