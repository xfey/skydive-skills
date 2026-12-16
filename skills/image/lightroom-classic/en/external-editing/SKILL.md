---
name: lightroom-classic-external-editing
title: "Edit In Photoshop, Smart Objects and round-trip files"
description: "External Editing sets the file format, color space and bit depth for rendered edits that return to the catalog."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["External Editing", "Photoshop", "Smart Object", "TIFF"]
sources:
  - title: "External editing preferences in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/work-with-external-editors/external-editing-preferences.html"
  - title: "Open Lightroom Classic photos in external applications"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/work-with-external-editors/open-lightroom-photos-external-applications.html"
  - title: "用Lightroom和Photoshop调整人像摄影后期流程-数码摄影网"
    url: "https://www.sheying5.com/sheyinghouqi/212.html"
---

# Edit In Photoshop, Smart Objects and round-trip files

**Lightroom Classic > Preferences** (Windows **Edit > Preferences**) **> External Editing** sets TIFF or PSD, color space, bit depth and **Stack With Original**. Use 16 bits for extensive tonal work.

1. **Cmd+E** (Windows **Ctrl+E**) runs **Photo > Edit In > Edit in Adobe Photoshop**. A raw opens with Develop settings. If Camera Raw versions differ, choose **Render using Lightroom Classic** to preserve the current appearance.
2. For a TIFF, PSD or JPEG choose **Edit a Copy with Lightroom Adjustments** for a new rendered copy. **Edit a Copy** and **Edit Original** bypass catalog adjustments. The latter saves back to the existing file.

![Raw + edits · PSD / TIFF · Save → catalog](./assets/controls.svg)

3. For editable raw settings use **Cmd+Option+X** (Windows **Ctrl+Alt+X**) for **Open as Smart Object in Photoshop**. Double-click the layer thumbnail in Photoshop to revisit Camera Raw.
4. Choose **File > Save** in Photoshop and retain the proposed name and location. Return to the original folder in Lightroom Classic and expand the stack to find the edited file.
