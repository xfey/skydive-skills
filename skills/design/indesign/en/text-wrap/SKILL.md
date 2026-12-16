---
name: indesign-text-wrap
title: "Text wrap contours, offsets and exceptions"
description: "Choose rectangular or subject-based exclusion areas and exempt individual text frames."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Text Wrap", "Detect Edges", "Select Subject", "Ignore Text Wrap"]
sources:
  - title: "Apply text wrap"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/composition-and-text-wrapping/apply-text-wrap.html"
  - title: "Set text composition"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/composition-and-text-wrapping/set-text-composition.html"
  - title: "Apply clipping paths to graphics"
    url: "https://helpx.adobe.com/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/apply-clipping-paths.html"
---

# Text wrap contours, offsets and exceptions

The wrapped object defines an exclusion area. Text frames decide whether to honor it.

1. **Shape.** Select the object and open `Window > Text Wrap`. **Wrap Around Bounding Box** uses the rectangle. **Wrap Around Object Shape** follows a contour. Jump Object prevents text on either side.

2. **Contour.** Use Show Options. In Contour Options choose **Detect Edges** for a contrasting background or **Select Subject** for automatic subject detection where available. An alpha channel or Photoshop path supplies a saved silhouette.

![Bounding box · Constant rectangular clearance · Object shape · Offset follows the contour](./assets/text-wrap.svg)

3. **Offset.** Positive values expand the clearance, negative values pull text inward. Unlink the rectangle offsets for unequal sides. **Wrap To** limits flow to a side or the largest available area.

4. **Exceptions.** Select the receiving text frame and use `Object > Text Frame Options > Ignore Text Wrap`. For stacking-sensitive wrap enable **Text Wrap Only Affects Text Beneath** in Composition preferences.
