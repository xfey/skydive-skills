---
name: macos-shortcuts-screenshot-ocr
title: "Take Screenshot and Live Text recognition"
description: "Choose a full screen, region or window and extract text from the captured image."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Take Screenshot", "Window", "Extract Text from Image"]
sources:
  - title: "Take a screenshot · Apple Support"
    url: "https://support.apple.com/guide/mac-help/take-a-screenshot-mh26782/mac"
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Use Repeat actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-repeat-actions-apdc11deb2c1/7.0/mac/26"
---

# Take Screenshot and Live Text recognition

Choose a full screen, region or window and extract text from the captured image.

1. Search the Mac action library for **Take Screenshot**. Choose full screen for the display or interactive capture to select the target at runtime.

2. In interactive selection drag across a region. For a window press Space when the crosshair appears, move the camera pointer over the window and click.

3. If macOS requests capture access, review `System Settings > Privacy & Security > Screen & System Audio Recording` for the requesting app.

![Take Screenshot — Interactive → Window — Space → click → Extract Text from Image — Recognized text](./assets/diagram.svg)

4. Add **Extract Text from Image** and select the screenshot token. Crop a busy image before recognition to limit which lines Live Text reads.

5. For multiple images use **Repeat with Each** and combine the text results with new lines. Keep the image token for any later **Save File** action.
