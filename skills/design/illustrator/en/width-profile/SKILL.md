---
name: illustrator-width-profile
title: "Draw a tapered flourish and save its width profile"
description: "Build an asymmetric downstroke, taper both ends and transfer the weight pattern to another curve."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Width tool, calligraphy, variable stroke, width profile]
sources:
  - title: "Create variable-width strokes"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-variable-width-strokes.html"
  - title: "Edit appearance attributes"
    url: "https://helpx.adobe.com/illustrator/desktop/special-effects-styles/apply-graphic-styles/edit-appearance-attributes.html"
---

# Draw a tapered flourish and save its width profile

The center path controls the gesture. Three width points control the pressure of this pen flourish.

1. Draw an open S curve with **Pen (P)** and a solid **2 pt** stroke. For stacked strokes, first target the desired row in `Window > Appearance`.
2. Use **Width (Shift+W)** and drag outward around the first third of the curve. Double-click the diamond to open **Width Point Edit**.

![Control width on each side · Place a width point · 2 pt + 6 pt across the path](./assets/setup.svg)

3. Unlink the sides and enter **Side 1 2 pt**, **Side 2 6 pt**. The stroke spans **8 pt** here while its center path stays put.
4. Add a point at each endpoint. Pull the handles in to nearly zero. Drag the broad point along the stroke to shift the heavy section.
5. Open the width profile list in **Stroke** and choose **Add to Profiles**. Name it and apply it to another solid stroke. Adjust weight to scale the whole profile.

![Keep the weight pattern editable · Move the pressure peak · Apply the profile to another curve](./assets/result.svg)
