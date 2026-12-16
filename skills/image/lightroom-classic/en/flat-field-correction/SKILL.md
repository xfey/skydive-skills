---
name: lightroom-classic-flat-field-correction
title: "Flat-Field Correction with calibration frames"
description: "Flat-Field Correction measures uneven illumination and color cast from a matched reference frame and writes corrected DNGs."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Flat-Field Correction", "Calibration Frame", "DNG"]
sources:
  - title: "Flat-Field Correction"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/flat-field-correction.html"
  - title: "How to manage photos within folders in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/manage-catalogs-and-files/photos.html"
---

# Flat-Field Correction with calibration frames

**Library > Flat-Field Correction** uses a frame shot through a translucent diffuser to model shading from the optical setup.

1. Keep lens, aperture, focal length and any shift position constant within a set. Capture another evenly illuminated reference when any of those changes.

2. In Grid (**G**) sort by capture time. Select the regular photos and corresponding references in their original interleaved order before opening the command.

![Matched optics · Flat reference · Corrected DNG](./assets/controls.svg)

3. Enable **Only Correct Color Cast** to retain natural falloff. Leave it unchecked to compensate both brightness and color. **Only Convert Raw Files** excludes rendered files.

4. Set DNG compatibility and JPEG preview size. Leave **Delete Originals After Successful Conversion** off to retain the input files for comparison with the corrected DNGs.
