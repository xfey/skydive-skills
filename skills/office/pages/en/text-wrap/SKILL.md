---
name: pages-text-wrap
title: "Text Wrap, contour fit and alpha threshold"
description: "Choose which sides admit text and how transparent pixels affect the wrap boundary."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Text Wrap", "Around", "Text Fit", "Alpha"]
sources:
  - title: "Place objects with text in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/place-objects-with-text-tand6205cf6d/14.2/mac/1.0"
  - title: "Edit an image in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/edit-an-image-tan0fbbd8428/15.4/mac/1.0"
---

# Text Wrap, contour fit and alpha threshold

Choose which sides admit text and how transparent pixels affect the wrap boundary.

1. Select the floating object and open `Format > Arrange > Text Wrap`. **Automatic** picks a flow pattern from its position relative to nearby text.

2. **Around** lets text flow on any side with room. **Above and Below** reserves the full band beside the object, preventing narrow strips of text.

3. **None** lets text pass behind or across the object. Layer order then affects legibility. Use **Spacing** with a wrapping mode to increase clearance without resizing the graphic.

![Around — Both sides · Above and Below — Clear sides · Text Fit — Follow outline · None — Allow overlap](./assets/diagram.svg)

4. Use the right **Text Fit** button to follow a nonrectangular outline. Switch to the rectangular fit if text should align to a straight bounding edge.

5. For an image with transparency, vary **Alpha** to admit text through transparent regions. An opaque white background has no transparent area, so first use `Format > Image > Remove Background`.
