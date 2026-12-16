---
name: premiere-pro-alpha-export
title: "Alpha Export: ProRes 4444, Transparency and Matte-Only Files"
description: "Export color with embedded transparency or render a separate grayscale alpha pass."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["alpha channel", "ProRes 4444", "QuickTime", "matte"]
sources:
  - title: "Basic video export settings in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/basic-video-settings.html"
  - title: "Supported export file formats in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/supported-export-file-formats.html"
  - title: "Modify clip properties in Adobe Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/modify-clip-properties/modifying-clip-properties-with-interpret-footage.html"
---

# Alpha Export: ProRes 4444, Transparency and Matte-Only Files

Alpha stores coverage. A solid background beneath a graphic fills transparent pixels before encoding.

1. Turn off background track output. In **Program Monitor** open the wrench menu > **Transparency Grid**. The checkerboard identifies areas with less than full opacity.

2. Press **Cmd+M** (Windows **Ctrl+M**). In **Media File** choose **Format > QuickTime** and **Video > Video Codec > Apple ProRes 4444**. ProRes 422 variants discard alpha.

3. Under **Video** expand **More** and choose a **Depth** option containing **+ alpha**. Keep **Render Alpha Channel Only** off to include color with transparency.

![Color and alpha export choices](./assets/controls.svg)

4. For a separate matte, enable **Render Alpha Channel Only**. White represents full coverage, black transparency and gray partial coverage. Keep frame size, rate and range identical to the color pass.

5. Reimport with **Cmd+I** (Windows **Ctrl+I**) and place over a contrasting background. For unexpected fringes, inspect **Modify > Interpret Footage** on the Project item for alpha interpretation.
