---
name: pixelmator-pro-web-slices
title: "Layer slices and 1×, 2× and 3× assets"
description: "Combine canvas regions and layer slices with independent formats, suffixes and scales."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Slice", "Export for Web", "scale factor"]
sources:
  - title: "Divide documents into slices for web export in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix11e423acc/mac"
  - title: "Export a document for the web in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixdae75632d/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
  - title: "Export an image or video for the web"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/export-and-share-images/export-an-image-or-video-for-the-web"
---

# Layer slices and 1×, 2× and 3× assets

1. Open `Share > Export for Web` (`K`). Drag across the canvas for a manual slice. Control-click a suggested region outside existing slices and choose **Promote to Slice**.

2. For a layer-based asset drag a layer or group from Layers to the top of the Export for Web pane. Layer slices and hand-drawn slices can coexist.

3. Move a manual slice by dragging its body. Resize with black handles. Double-click the pane entry to rename it. Reorder overlapping slices by dragging their rows.

![1× · 32 px / 2× · 64 px / 3× · 96 px](./assets/diagram.svg)

4. Select slices together to share settings. Choose PNG, JPEG, GIF or WebP and set scale to 1×. Click **Add Format** twice to add 2× and 3× variants.

5. Set **Suffix** to `@2x` and `@3x` on the larger variants. A 32 px slice produces widths of 32, 64 and 96 px. Raster enlargement cannot restore missing source detail.

6. Click **Export** for all slices. For a subset select the rows, Control-click one and choose **Export**. **Delete Slice** removes one region and **Clear Slices** removes all.
