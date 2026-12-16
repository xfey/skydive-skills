---
name: gimp-bucket-line-art
title: "Bucket Fill line detection and gap closure"
description: "Fill bounded regions on a layer separate from the line source."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Bucket Fill", "Boundary", "Close gap", "Underfill", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Bucket Fill"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-bucket-fill.html"
  - title: "GIMP 3.0 — Patterns Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-pattern-dialog.html"
---

# Bucket Fill line detection and gap closure

Line art detection derives boundaries from another drawable and can bridge small breaks.

`Tools > Paint Tools > Bucket Fill` · **Shift+B**

1. Create a transparent fill layer below the lines. Choose foreground, background or pattern as the fill material.
2. Choose the line art detection area mode. Set the source to the layer above when that layer contains the outlines.
3. Use opacity detection for transparent line work or grayscale detection for dark lines on a solid light background.

![Boundary · Close gap · Underfill](./assets/diagram.svg)

4. Enable automatic closure and raise maximum gap length just past the break width. Excessive closure seals intended openings.
5. Click inside a region. Adjust growth under the line to hide unfilled fringes, then inspect with the line layer hidden.
