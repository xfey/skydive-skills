---
name: lightroom-classic-soft-proofing
title: "Soft Proofing, gamut warnings and proof copies"
description: "Soft Proofing previews an output profile and stores print-specific corrections on a virtual copy."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Soft Proofing", "Gamut", "ICC", "Proof Copy"]
sources:
  - title: "Develop module options in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "How to manage color in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/workspace/color-management.html"
  - title: "Work with print job options and settings in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/print-photos/print-job-options-settings.html"
---

# Soft Proofing, gamut warnings and proof copies

**S** toggles **Soft Proofing** in Develop (**D**). Press **T** to expose the toolbar checkbox. The proof controls replace the usual histogram area.

1. Under **Profile > Other**, enable the printer, ink and paper ICC profile. Select it and turn on **Simulate Paper & Ink** when supported to estimate paper white and maximum black.
2. Compare **Perceptual** for preserving color relationships against **Relative** for preserving in-gamut colors and remapping outliers. The result depends on the profile.

![Monitor · Destination · Both](./assets/controls.svg)

3. Click the upper warning icons. Blue exceeds the monitor gamut, red exceeds the destination and pink exceeds both. **Shift+S** toggles the destination warning.
4. Choose **Create Proof Copy** before correcting saturation or shadows. Print that copy with the same profile and intent. For screen delivery, export with the corresponding RGB space.
