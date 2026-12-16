---
name: indesign-color-swatches
title: "Process, spot, tint and mixed ink swatches"
description: "Define the inks behind a color, create linked tints and calculate mixed ink series."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Swatches", "Process", "Spot", "Mixed Ink", "Tint"]
sources:
  - title: "Swatch types"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/define-and-manage-color-assets/swatch-types.html"
  - title: "Create and define new swatches"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/define-and-manage-color-assets/create-and-define-new-swatches.html"
  - title: "Create and edit tints"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/define-and-manage-color-assets/create-and-edit-tints.html"
  - title: "Create mixed ink swatches and groups"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/define-and-manage-color-assets/create-mixed-ink-swatches-and-groups.html"
  - title: "Manage inks for separation"
    url: "https://helpx.adobe.com/indesign/desktop/print/ink-and-color-management/manage-inks-for-separation.html"
---

# Process, spot, tint and mixed ink swatches

Color Type determines which plates a swatch uses. The same screen appearance can represent different separations.

1. **Process.** Open `Window > Color > Swatches > New Color Swatch`. Choose Process and CMYK. Channel percentages specify contributions from the four process inks.

2. **Spot.** Choose Spot to create a named separation. Reuse the same ink name across files. In Ink Manager, alias duplicate spot names or convert spots to process when required by the output method.

![Process tint · C80 M40 → C40 M20 · Mixed ink group · Fixed spot + three black tints](./assets/color-swatches.svg)

3. **Tint.** Select a base, adjust Tint from 0 to 100% and click New Swatch. A 50% tint of C80 M40 gives C40 M20. Editing the base updates its tints. A spot tint stays on the same plate.

4. **Mixed ink.** With a spot swatch present, choose New Mixed Ink Group. Combine at least one spot with other inks. Initial 20%, Repeat 2 and Increment 10% yield 20/30/40%. Preview combinations before creating the group.
