---
name: after-effects-transparent-video-export
title: "Transparent video export with ProRes 4444 and VP9 WebM"
description: "Render RGB and alpha, correct premultiplication errors and retain transparency through Shutter Encoder."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["ProRes 4444", "RGB + Alpha", "Straight", "WebM", "VP9"]
sources:
  - title: "Basics of rendering and exporting in After Effects CC"
    url: "https://helpx.adobe.com/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
  - title: "Importing and interpreting footage items in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-footage-items/import-and-interpret-footage-items/importing-interpreting-footage-items.html"
  - title: "Shutter Encoder • VP9 and Enable alpha"
    url: "https://www.shutterencoder.com/documentation/"
---

# Transparent video export with ProRes 4444 and VP9 WebM

A black composition viewer can hide both opaque backgrounds and bad edge colors. Test over contrasting solids.

1. Hide background layers. Enable **Toggle Transparency Grid** in the Composition panel. Add the comp via `Composition > Add to Render Queue` (**Cmd+M**, Windows **Ctrl+M**).

2. Click the **Output Module** template name. Choose **Format > QuickTime**, then **Format Options > Video Codec > Apple ProRes 4444**. The 422 variants omit alpha.

![Alpha handoff · Transparency · 4444 master · WebM over color](./assets/diagram.svg)

3. Set **Channels > RGB + Alpha**, **Color > Straight (Unmatted)**. The depth should include a **+**. Set **Output To**, then click **Render**.

4. Reimport the MOV over light and dark solids. For fringes open `File > Interpret Footage > Main`. Match **Straight** to this master. For a premultiplied source choose **Premultiplied** and its actual matte color.

5. For WebM, load the MOV in the separate **Shutter Encoder** app. Choose **VP9** and **.webm**, enable **Advanced features > Enable alpha**, then **Start function**. Check playback over a colored page in the target browser. Decoder support varies.

![Dark fringe  /  Correct alpha interpretation](./assets/preview.png)
