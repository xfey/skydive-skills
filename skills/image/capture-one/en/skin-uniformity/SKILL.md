---
name: capture-one-skin-uniformity
title: "Skin Tone reference and Uniformity controls"
description: "Uniformity pulls variations toward a sample. The regular adjustment sliders shift the selected colors together."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Color Editor", "Skin Tone", "Uniformity", "Hue", "Saturation", "Lightness"]
sources:
  - title: "Color Editor: Skin Tone"
    url: "https://support.captureone.com/hc/en-us/articles/360002596077-Color-Editor-Skin-Tone"
  - title: "Color Editor: Advanced (Capture One 16.8 and older)"
    url: "https://support.captureone.com/hc/en-us/articles/360002601978-Color-Editor-Advanced-Capture-One-16-8-and-older"
  - title: "Color Editor: Advanced"
    url: "https://support.captureone.com/hc/en-us/articles/39995923218845-Color-Editor-Advanced"
---

# Skin Tone reference and Uniformity controls

Uniformity pulls variations toward a sample. The regular adjustment sliders shift the selected colors together.

1. In **Color Editor > Skin Tone**, sample the tone to keep. Avoid specular highlights and deep shadow. Expand the wedge to include both the preferred tone and the unwanted color shifts.

2. Toggle **View Selected Color Range**. If lips or surroundings share the interval, restrict the correction with a local skin mask.

![Sample (Keep the center tone) · Hue Uniformity (Narrow hue spread) · Lightness (Retain modeling)](./assets/controls.svg)

3. Raise **Uniformity > Hue** to reduce hue spread. Increase **Saturation** to reduce differences in color strength. Leave Hue at zero if only the intensity should converge.

4. **Lightness** also pulls bright and dark areas together. Keep it lower to preserve facial contours. In 16.9+, **Advanced** also offers Uniformity for arbitrary color ranges.
