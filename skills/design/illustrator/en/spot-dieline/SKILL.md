---
name: illustrator-spot-dieline
title: "Spot-color separations: cut contours and Overprint Stroke"
description: "Spot-color swatches define a separate cut plate, while Overprint Stroke controls whether underlying process inks are knocked out."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [dieline, spot color, Overprint Stroke, Overprint Preview, Separations Preview]
sources:
  - title: "Create spot-color swatches"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/use-swatches/create-spot-color-swatches.html"
  - title: "Set up and manage overprinting"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/apply-transparency-and-blending/set-up-and-manage-overprinting.html"
  - title: "Preview color separations"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/learn-color-basics/preview-color-separations.html"
  - title: "Default keyboard shortcuts for Illustrator"
    url: "https://helpx.adobe.com/illustrator/desktop/get-started/preferences-and-settings/default-keyboard-shortcuts-for-illustrator.html"
---

# Spot-color separations: cut contours and Overprint Stroke

A layer organizes the cut path. The spot swatch assigned to the stroke creates the separation.

1. **Prepare a contour.** Put one closed, unfilled path above the print artwork in `Window > Layers`. Extend edge artwork beyond the contour by the required bleed.
2. **Define the ink.** In `Window > Swatches` choose **New Swatch > Color Type > Spot Color**. Use the exact name specified by the output provider. A process swatch with the same display color produces no separate plate.

![Keep the cut path separate · Cut contour above printed art · Background extends past the cut](./assets/setup.svg)

3. **Assign the stroke.** Apply the spot swatch at 100% tint to the stroke. Use the specified weight, for example 0.25 pt. Outlining a stroke creates two edges instead of a single centerline.
4. **Control knockout.** When required, enable **Overprint Stroke** in `Window > Attributes`. Toggle `View > Overprint Preview` with **Option+Shift+Cmd+Y** (Windows **Alt+Shift+Ctrl+Y**) to simulate the underlying inks.
5. **Inspect plates.** In a CMYK document enable **Overprint Preview** in `Window > Separations Preview`. **Option**-click (Windows **Alt**-click) the spot eye to isolate it. Restore all, then hide the spot to inspect process inks for gaps. Eye icons affect preview only.

![Inspect each separation · Spot plate · one closed contour · CMYK only · no white seam](./assets/result.svg)
