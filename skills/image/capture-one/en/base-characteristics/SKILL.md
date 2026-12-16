---
name: capture-one-base-characteristics
title: "Camera ICC profiles and base film curves"
description: "Base Characteristics pairs a camera color interpretation with a tone response before creative adjustments."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Base Characteristics", "ProStandard", "Film Standard", "Linear Response"]
sources:
  - title: "Selecting an alternative ICC profile"
    url: "https://support.captureone.com/hc/en-us/articles/360002593678-Selecting-an-alternative-ICC-profile"
  - title: "Selecting an alternative tone curve"
    url: "https://support.captureone.com/hc/en-us/articles/360002593758-Selecting-an-alternative-tone-curve"
  - title: "ProStandard camera profiles"
    url: "https://support.captureone.com/hc/en-us/articles/360015331377-ProStandard-camera-profiles"
---

# Camera ICC profiles and base film curves

**Base Characteristics** pairs a camera color interpretation with a tone response before creative adjustments.

1. Select a RAW variant and open **Base Characteristics > ICC Profile**. Compare the camera’s Generic and ProStandard profiles where offered. ProStandard aims to keep hues stable as brightness changes.

2. **Curve > Auto** follows the selected profile. **Film Standard** gives deep blacks and bright midtones. Choose an explicit curve to hold the response fixed when comparing profiles.

![Film Standard (Deep blacks) · Film Extra Shadow (Open shadows) · Linear Response (Low contrast)](./assets/controls.svg)

3. **Film Extra Shadow** reduces contrast in the shadows. **Film High Contrast** deepens shadows and brightens highlights.

4. Choose **Linear Response** for a flatter starting point and shape contrast in **Curve**. The delivery ICC profile belongs in the export recipe.
