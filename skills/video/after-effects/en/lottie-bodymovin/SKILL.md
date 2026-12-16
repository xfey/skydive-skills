---
name: after-effects-lottie-bodymovin
title: "Bodymovin export settings for Lottie JSON"
description: "Prepare vector paths, choose how to export fonts and package linked assets for the target player."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Bodymovin", "Lottie", "JSON", "SVG", "web animation"]
sources:
  - title: "Extrude text and shape layers in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-3d-composition/extruding-text-and-shape-layers/extruding-text-shapes.html"
  - title: "Lottie • After Effects and Bodymovin settings"
    url: "https://lottie.airbnb.tech/#/after-effects"
  - title: "School of Motion • Everything You Need To Know To Make Web/UI Animations With LottieFiles"
    url: "https://schoolofmotion.com/blog/everything-make-web-ui-animations-lottiefiles"
---

# Bodymovin export settings for Lottie JSON

Use a delivery copy of the comp at the intended display size. Bodymovin is a separately installed After Effects extension.

1. Select Illustrator artwork and use `Layer > Create > Create Shapes from Vector Layer`. Inspect fills and holes, then remove the redundant hidden AI layer from the delivery copy.

2. Favor 2D transforms, solid fills and strokes. Rebuild essential glow or blur with translucent shapes if the target player lacks those effects. Keep the background transparent.

![Vector delivery · Illustrator · Shape layers · JSON + assets](./assets/diagram.svg)

3. Open `Window > Extensions > Bodymovin`. Refresh the composition list, select only the delivery comp and choose a destination ending in `.json`.

4. Click the gear beside the comp. Enable **Glyphs** for fixed lettering without a runtime font. For live text leave it off and supply the font to the player. Enable **Demo** for an HTML preview.

5. Click **Render**. Deliver the JSON with any referenced **images** folder in its original relative location. Test the loop and masks in the actual web or mobile renderer as their feature support differs.
