---
name: gimp-icc-profiles
title: "ICC assignment and profile conversion"
description: "Correct an incorrectly tagged image or convert to a destination RGB space."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Assign Color Profile", "ICC", "Convert to Color Profile", "sRGB", "Color Management"]
sources:
  - title: "GIMP 3.0 — Assign Color Profile"
    url: "https://docs.gimp.org/3.0/en/gimp-image-color-profile-assign.html"
  - title: "GIMP 3.0 — Convert to Color Profile"
    url: "https://docs.gimp.org/3.0/en/gimp-image-color-profile-convert.html"
  - title: "GIMP 3.0 — Color Management"
    url: "https://docs.gimp.org/3.0/en/gimp-prefs-color-management.html"
---

# ICC assignment and profile conversion

Assignment changes what existing numbers mean. Conversion calculates new numbers to preserve appearance within the destination gamut.

`Image > Color Management > Assign Color Profile`

1. Inspect the current profile in the dialog. Assign only the known source profile to untagged or mistagged data.
2. For a correctly tagged image cancel assignment. Use `Image > Color Management > Convert to Color Profile` to change the working space.
3. Select the destination ICC file. Relative colorimetric preserves in-gamut colorimetry relative to white. Compare perceptual mapping where supported.

![RGB codes · Appearance · Target gamut](./assets/diagram.svg)

4. Configure the display profile in color management preferences. A monitor profile belongs to the display pipeline.
5. For broad web compatibility convert an output copy to sRGB and enable profile inclusion in the exporter. Keep the wide-gamut master.
