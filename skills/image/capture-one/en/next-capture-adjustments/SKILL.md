---
name: capture-one-next-capture-adjustments
title: "Next Capture Adjustments and metadata sources"
description: "Tether > Next Capture Adjustments has separate sources for the ICC profile, metadata, adjustments and Styles."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Next Capture Adjustments", "Copy from Last", "Copy from Primary", "Metadata"]
sources:
  - title: "Adding adjustments to captured images"
    url: "https://support.captureone.com/hc/en-us/articles/360002556677-Adding-adjustments-to-captured-images"
  - title: "Adding metadata to captured images"
    url: "https://support.captureone.com/hc/en-us/articles/360002556377-Adding-metadata-to-captured-images"
  - title: "Applying Styles and Presets to captured images"
    url: "https://support.captureone.com/hc/en-us/articles/360002557838-Applying-Styles-and-Presets-to-captured-images"
  - title: "Selecting the appropriate capture preview"
    url: "https://support.captureone.com/hc/en-us/articles/360002556797-Selecting-the-appropriate-capture-preview"
---

# Next Capture Adjustments and metadata sources

**Tether > Next Capture Adjustments** has separate sources for the ICC profile, metadata, adjustments and Styles.

1. Under **All Other**, choose **Copy from Last** to pass edits on the most recent capture to the next. A new correction on frame two will carry into frame three.

2. For a fixed reference, set **Camera > Auto Select New Capture > Never**, select the reference and choose **Copy from Primary**. Changing the white-bordered selection changes the source.

![Copy from Last (1 → 2 → 3) · Copy from Primary (1 → 2 and 3) · Clipboard (Selected fields only)](./assets/controls.svg)

3. Use **Copy from Clipboard** for an explicit subset. Under **Metadata**, choose **Copy specific from Primary** to carry IPTC fields while excluding star ratings and tags.

4. Choose a Style or Preset under **Styles**. To stop inheritance, reset All Other and Metadata to **Defaults** and Styles to **None** separately.
