---
name: photoshop-actions-image-processor
title: "Actions recording and Image Processor batch conversion"
description: "Separate recorded edits from resizing, color profile conversion and JPEG, PSD or TIFF output."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Actions, Image Processor, batch, JPEG, sRGB]
sources:
  - title: "Record actions in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/automate-tasks/create-record-actions/record-an-action.html"
  - title: "Convert files with Image Processor in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/automate-tasks/process-a-batch-of-files/convert-files-with-the-image-processor.html"
  - title: "LFL#26 How to Make Actions in Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/lfl26-make-actions-photoshop/"
---

# Actions recording and Image Processor batch conversion

**Image Processor** opens and writes the files. Keep the recorded action limited to edits that should run on each document.

1. Open `Window > Actions`. In the classic list view create an action set, choose **Create new action**, select the set and click **Record**.
2. Perform the edits and click **Stop**. Omit **Open**, **Save As** and **Close**. Commands that select layers by name depend on matching names in every file.
3. Choose `File > Scripts > Image Processor`. Set source and output folders. Select one or more formats. **JPEG Quality** ranges from **0–12**. **Resize to Fit** preserves aspect ratio within the specified width and height.

![Resize to Fit · 3 ∶ 2, 2 ∶ 3, 2048 px limit](./assets/diagram.svg)

4. Equal width and height limits constrain the long edge in either orientation. For web JPEGs check **Convert Profile to sRGB** and **Include ICC Profile**. Select the set and action in **Run Action** and click **Run**.
5. If every file pauses, turn off the dialog toggle beside the recorded command in **Actions**.

![Batch settings · Actions, Resize to Fit, JPEG](./assets/settings.svg)
