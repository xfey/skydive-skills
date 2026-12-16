---
name: illustrator-spot-dieline
title: "Separate a spot-color cut contour from print artwork"
description: "Put a closed die line on its own plate, apply overprint when requested and inspect the inks underneath."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [dieline, spot color, Overprint Stroke, Separations Preview]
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

# Separate a spot-color cut contour from print artwork

Use the finisher’s exact spot name, stroke weight and overprint specification. **CutContour** at **0.25 pt** is an example for a CMYK sticker.

1. Put one closed cut path on a top layer called **Cut** above the printed design. Give it no fill. Extend the printed background past the cut path by the specified bleed.
2. In `Window > Swatches` click **New Swatch**, select **Color Type > Spot Color** and name it **CutContour**. Use a conspicuous preview color such as 100% magenta.

![Keep the cut path separate · Cut contour above printed art · Background extends past the cut](./assets/setup.svg)

3. Target the **Stroke**, apply the spot swatch at **0.25 pt** and leave the line as a single center path. Outlining the stroke creates two edges.
4. If specified, enable **Overprint Stroke** in `Window > Attributes`. Toggle `View > Overprint Preview` with **Option+Shift+Cmd+Y** (Windows **Alt+Shift+Ctrl+Y**).
5. In `Window > Separations Preview` enable **Overprint Preview**. **Option**-click (Windows **Alt**-click) the spot eye to isolate one contour. Restore the plates, then hide the spot to check for a white knockout.

![Inspect each separation · Spot plate · one closed contour · CMYK only · no white seam](./assets/result.svg)
