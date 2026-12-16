---
name: macos-finder-image-actions
title: "Rotate, convert and remove image backgrounds"
description: "Use Finder Quick Actions to change orientation, export smaller images or isolate a subject."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Rotate Left", "Convert Image", "Remove Background"]
sources:
  - title: "Perform quick actions in the Finder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/perform-quick-actions-in-the-finder-on-mac-mchl97ff9142/26/mac/26"
  - title: "Use the Preview pane in the Finder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/use-the-preview-pane-in-the-finder-on-mac-mchl1e4644c2/mac"
---

# Rotate, convert and remove image backgrounds

Use Finder Quick Actions to change orientation, export smaller images or isolate a subject.

1. Control-click images and choose **Quick Actions**. Alternatively, press `⇧⌘P` and use the buttons at the bottom of the Preview pane or its **More** menu.

2. **Rotate Left** turns the selected originals one quarter turn. Hold `⌥` for **Rotate Right**. Duplicate with `⌘D` first if the originals must stay unchanged.

3. Choose **Convert Image** and select JPEG, PNG or HEIF. Set **Image Size** to Actual Size to preserve pixel dimensions or choose a smaller preset.

![Rotate Left → 90° counterclockwise · Convert Image → HEIF → JPEG · Remove Background → Subject → transparent PNG](./assets/diagram.svg)

4. Use **Preserve Metadata** when the new files should carry source details. JPEG flattens transparency, so choose PNG for cutouts.

5. **Remove Background** creates a PNG beside a supported source. Open the result with Space and zoom in to inspect edges around the detected subject.

6. If an action is missing, select one supported image and choose `More > Customize` in Preview to manage Finder extensions. Mixed selections can hide actions.
