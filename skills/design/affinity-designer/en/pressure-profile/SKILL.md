---
name: affinity-designer-pressure-profile
title: "Stroke pressure curves and saved profiles"
description: "Design tapers on a normalized chart and reuse the same profile on other paths."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Constant", "Taper", "Double taper", "Pressure", "Save Profile"]
sources:
  - title: "Affinity Designer 2 · Pressure sensitivity"
    url: "https://affinity.help/designer2/en-US.lproj/pages/CurvesShapes/pressure.html"
  - title: "Affinity Designer 2 · Edit on-page pressure profiles"
    url: "https://affinity.help/designer2/en-US.lproj/pages/CurvesShapes/edit_pressureProfiles.html"
  - title: "Affinity Designer 2 · Stroke panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/strokePanel.html"
---

# Stroke pressure curves and saved profiles

Design tapers on a normalized chart and reuse the same profile on other paths.

1. Select a curve, open **Window > Stroke**, set **Width**, then click **Pressure**. The horizontal axis runs from path start to end. Higher points produce more pressure at that position.

2. Drag an unselected end point vertically to move both ends together. Click one end to select it separately and lower it toward zero for a one-sided taper.

![Stroke pressure curves and saved profiles · Constant · Taper · Double taper](./assets/controls.svg)

3. Click the graph to add a point. Lower both ends and raise the middle for a double taper. Move the peak horizontally to shift the widest part. Select an added point and press **Delete** (**Del**) to remove it.

4. Choose **Save Profile** and click the saved thumbnail on another stroke. The chart shares points with **Stroke Width Tool (W)**. Brush **Size Variance** and **Opacity Variance** determine how texture responds.
