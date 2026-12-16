---
name: acrobat-distiller-folders
title: "Distiller watched folders and conversion presets"
description: "Associate PostScript input folders with independent PDF settings, queues and output locations."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Acrobat Distiller", "Watched Folders", "PostScript", "joboptions"]
sources:
  - title: "Create Watched Folders in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/explore-advanced-conversion-settings/set-watched-folders.html"
  - title: "Create PDFs using Acrobat Distiller"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/explore-advanced-conversion-settings/manage-conversion-queue.html"
  - title: "Adobe PDF presets overview"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/explore-advanced-conversion-settings/pdf-presets-overview.html"
---

# Distiller watched folders and conversion presets

Associate PostScript input folders with independent PDF settings, queues and output locations.

1. Open Acrobat Distiller from **Applications > Adobe Acrobat** (Windows search Start for **Acrobat Distiller**). Choose `Settings > Watched Folders > Add Folder`. Distiller creates **In** and **Out** under the selected directory.

2. Select the folder and choose **Edit Settings** for compression, font embedding and color options. Settings are stored as `folder.joboptions`. **Load Settings** applies an existing preset to that folder. Use different folders for different output requirements.

![In → PostScript · Preset → folder.joboptions · Out → Converted PDF](./assets/distiller-folders.svg)

3. Use **Edit Security** or **Clear Security** to manage folder-specific protection. Keep Distiller running and place PostScript files in **In**. Completed PDFs appear in **Out**. Existing PDFs belong in an Acrobat action for further processing.

4. Use **Pause** and **Resume** for the queue or **Cancel Job(s)** for a selected job. Double-click a completed entry to open the PDF. **Remove folder** stops monitoring while retaining both subfolders and their settings file.
