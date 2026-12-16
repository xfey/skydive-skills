---
name: gimp-print-resolution
title: "Print size, resolution and page placement"
description: "Set real-world dimensions without resampling and avoid a second scale in the printer driver."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Print Size", "PPI", "Print", "Page setup", "Output"]
sources:
  - title: "GIMP 3.0 — Print Size"
    url: "https://docs.gimp.org/3.0/en/gimp-image-print-size.html"
  - title: "GIMP 3.0 — Print"
    url: "https://docs.gimp.org/3.0/en/file-print-gtk.html"
  - title: "GIMP 3.0 — Scale Image"
    url: "https://docs.gimp.org/3.0/en/gimp-image-scale.html"
---

# Print size, resolution and page placement

Printed inches equal pixels divided by pixels per inch. Changing resolution here leaves the pixel count fixed.

`Image > Print Size`

1. Keep X and Y resolution linked for square pixels. At **300 ppi**, a 3000 × 2400 image measures **10 × 8 inches**.
2. Enter width in millimeters or inches to calculate the required resolution. Inspect the resulting height and effective ppi.
3. When actual pixel dimensions must change use `Image > Scale Image`. Upsampling alone adds no captured detail.

![Pixel count · Physical size · Page placement](./assets/diagram.svg)

4. Open `File > Print` with **Cmd+P** (Windows/Linux **Ctrl+P**) where the print plug-in is available. Choose paper, orientation and placement.
5. Compare margins with the printable area. Disable additional fit-to-page scaling for exact dimensions and avoid applying the printer profile twice.
