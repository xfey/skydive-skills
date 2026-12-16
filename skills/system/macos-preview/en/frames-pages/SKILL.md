---
name: macos-preview-frames-pages
title: "Extract animated GIF frames and TIFF pages"
description: "Expand a multi-image file and save an individual still without replacing the container."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Animated GIF", "Multipage TIFF", "New from Clipboard"]
sources:
  - title: "View an animated GIF’s frames · Apple Support"
    url: "https://support.apple.com/guide/preview/view-an-animated-gifs-frames-prvw1016/mac"
  - title: "Annotate an image · Apple Support"
    url: "https://support.apple.com/guide/preview/annotate-an-image-prvw1501/mac"
  - title: "Convert image file types · Apple Support"
    url: "https://support.apple.com/guide/preview/convert-image-file-types-prvw1012/mac"
---

# Extract animated GIF frames and TIFF pages

Expand a multi-image file and save an individual still without replacing the container.

1. `View > Thumbnails` (`⌥⌘2`) → click the arrow beside an animated GIF’s filename. Each child thumbnail represents one still frame.

2. Click a frame and use `↑` or `↓` to compare neighboring frames. For timed playback select the file in Finder and press Space for Quick Look.

3. A multipage TIFF can expose pages in the same sidebar. Select the individual page under the file heading. A single-image TIFF has no additional pages to expand.

![Expand · GIF or TIFF  /  Select · Frame 2  /  Copy · Still PNG](./assets/diagram.svg)

4. For the full frame or page, click inside the image and press `⌘A`. For a detail, drag with **Rectangular Selection**. Press `⌘C` and use `File > New from Clipboard` (`⌘N`).

5. Use `File > Export` in the new window and choose PNG for a lossless still. Check **Alpha** if the frame contains transparency.

6. A single still carries no GIF timing or other TIFF pages. Some optimized GIFs store only changed regions in later frames.
