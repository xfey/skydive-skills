---
name: illustrator-width-profile
title: "Width tool: asymmetric strokes and reusable width profiles"
description: "The Width tool edits stroke thickness on either side of a path and saves the distribution as a reusable profile."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Width tool, width points, variable stroke, width profile]
sources:
  - title: "Create variable-width strokes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-variable-width-strokes.html"
  - title: "Edit appearance attributes"
    url: "https://helpx.adobe.com/illustrator/desktop/special-effects-styles/apply-graphic-styles/edit-appearance-attributes.html"
---

# Width tool: asymmetric strokes and reusable width profiles

Width points control the stroke independently of the centerline. Use a solid stroke and target its row in Appearance if several strokes share a path.

1. **Place a point.** Choose **Width (Shift+W)**. Hover over the stroke until a hollow diamond appears. Drag outward to widen or inward to narrow the stroke at that position.
2. **Edit one side.** **Option**-drag (Windows **Alt**-drag) a side handle. For exact values double-click the point and unlink **Side 1** and **Side 2** in **Width Point Edit**. Total width equals their sum, for example 2 + 6 = **8 pt**.

![Control width on each side · Place a width point · 2 pt + 6 pt across the path](./assets/setup.svg)

3. **Redistribute width.** Drag a diamond along the path to shift a peak. **Shift**-click to select multiple points. Reduce endpoint widths toward zero for tapered ends.
4. **Save a profile.** In `Window > Stroke` open the width profile list, click **Add to Profiles** and name it. Select a different stroke and choose the saved profile to transfer the distribution.
5. **Scale or remove.** Change **Weight** to scale all widths together. Choose **Uniform** to clear variation. `Object > Path > Outline Stroke` turns the visible stroke into filled contours and removes width handles.

![Keep the weight pattern editable · Move the pressure peak · Apply the profile to another curve](./assets/result.svg)
