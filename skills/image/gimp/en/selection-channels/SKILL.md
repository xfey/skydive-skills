---
name: gimp-selection-channels
title: "Saved selections and channel arithmetic"
description: "Store soft selections and combine them without repainting their edges."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Save to Channel", "Channels", "Selection mask", "Intersection", "Selections"]
sources:
  - title: "GIMP 3.0 — Save to Channel"
    url: "https://docs.gimp.org/3.0/en/gimp-selection-to-channel.html"
  - title: "GIMP 3.0 — Channels Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-channel-dialog.html"
---

# Saved selections and channel arithmetic

A saved selection is a grayscale channel in the image. White carries full selection weight and black carries zero.

`Select > Save to Channel`

1. Open `Windows > Dockable Dialogs > Channels`. Rename the new entry below the color components.
2. Toggle its eye to inspect the overlay. Selecting its row makes the channel itself a paint target.
3. Right-click the saved row and choose **Channels to Selection** to restore its grayscale weights.

![Weights · Saved channel · Intersection](./assets/diagram.svg)

4. Use the add, subtract or intersect commands in the same menu to combine it with the active selection. The saved source stays intact.
5. Return to the layer thumbnail before painting. Save as XCF to retain named channels between sessions.
