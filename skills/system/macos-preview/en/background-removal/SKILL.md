---
name: macos-preview-background-removal
title: "Instant Alpha and automatic background removal"
description: "Choose a color tolerance by dragging or let Preview isolate the subject."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Instant Alpha", "Remove Background", "PNG"]
sources:
  - title: "Remove a background or extract an image · Apple Support"
    url: "https://support.apple.com/guide/preview/remove-a-background-or-extract-an-image-prvw15636/mac"
  - title: "Annotate an image · Apple Support"
    url: "https://support.apple.com/guide/preview/annotate-an-image-prvw1501/mac"
  - title: "Keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/guide/preview/keyboard-shortcuts-cpprvw0003/mac"
---

# Instant Alpha and automatic background removal

Choose a color tolerance by dragging or let Preview isolate the subject.

1. `Tools > Remove Background` (`⇧⌘K`) isolates a detected subject in one step. Undo with `⌘Z` if fine edges disappear.

2. For a nearly uniform background, open the Markup toolbar (`⇧⌘A`) and choose **Instant Alpha**. Start dragging on a representative background pixel.

3. The tint previews the selected neighboring pixels. Drag farther to widen tolerance or back toward the start to exclude the subject.

![Short drag · Narrow  /  Long drag · Broader  /  Delete · Transparent](./assets/diagram.svg)

4. Release and press `Delete`. Repeat with short drags inside disconnected pockets. If the subject was selected, use `Edit > Invert Selection` before deleting.

5. When asked to convert to PNG, click **Convert** for transparency. To keep the original JPEG, cancel, choose `File > Duplicate` and process the duplicate.

6. For similar foreground and background colors choose `Selection Tools > Smart Lasso` and trace the edge inside the thick band.
