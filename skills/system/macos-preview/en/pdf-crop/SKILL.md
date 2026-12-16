---
name: macos-preview-pdf-crop
title: "PDF crop bounds and recovery"
description: "Measure a visible page area and understand what survives outside it."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Crop Inspector", "Rectangular Selection", "Undo Crop"]
sources:
  - title: "Crop or rotate a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/crop-or-rotate-a-pdf-prvw11567/mac"
  - title: "View information about PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac"
  - title: "Revert changes to PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/revert-changes-to-pdfs-and-images-prvwf4697c5a/mac"
---

# PDF crop bounds and recovery

Measure a visible page area and understand what survives outside it.

1. `View > Show Markup Toolbar` (`⇧⌘A`) exposes **Rectangular Selection**. Drag around the content to keep, then move the outline or adjust its corners.

2. In `Tools > Show Inspector` (`⌘I`), open **Crop Inspector**. Choose units and read the selection dimensions before applying the crop.

3. Choose `Tools > Crop` (`⌘K`) or click **Crop** on the Markup toolbar. A PDF crop changes the visible page boundary.

![Select · Keep inside  /  Crop · Hidden margin  /  Restore · Full page](./assets/diagram.svg)

4. Heed the warning that content outside the crop may only be hidden. Other readers can reveal it. For permanent text removal use `Tools > Redact` on a duplicate.

5. Use `Edit > Undo Crop` (`⌘Z`) immediately. Later choose `File > Revert To > Browse All Versions` and find a snapshot from before the crop.

6. Hold `⌥` and click **Restore a Copy** to recover that earlier page area in a separate file.
