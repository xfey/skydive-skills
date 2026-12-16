---
name: after-effects-resume-image-sequence
title: "Image sequences — frame numbering and interrupted renders"
description: "Skip completed frames, fill gaps in a sequence and conform the imported frame rate."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Skip Existing Files", "PNG sequence", "Render Queue", "frame rate"]
sources:
  - title: "Basics of rendering and exporting in After Effects CC"
    url: "https://helpx.adobe.com/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
  - title: "Importing and interpreting footage items in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-footage-items/import-and-interpret-footage-items/importing-interpreting-footage-items.html"
---

# Image sequences — frame numbering and interrupted renders

A numbered sequence makes long renders recoverable frame by frame. This method needs individual image files.

1. Add the comp to the queue with **Cmd+M** (Windows **Ctrl+M**). Open **Output Module**, choose **PNG Sequence** and use **RGB + Alpha** for transparency.

2. Set **Output To** to an empty shot folder with a pattern such as `shot_[#####].png`. Save the project with the queue settings, then render.

![Sequence repair · 001–003 · 004 missing · 005–007](./assets/diagram.svg)

3. After interruption, check the last written image. Move any incomplete file aside. Duplicate the original queue item with **Cmd+D** (Windows **Ctrl+D**) and restore its exact output path if renamed.

4. Under **Render Settings** enable **Skip Existing Files**. Match the original start number, frame rate, time span and filename pattern. Render to fill gaps. Existing but outdated frames will also be skipped.

5. Import the first frame with **PNG Sequence** checked. Set `File > Interpret Footage > Main > Conform To Frame Rate` to the source fps. Drop into a matching comp, add the original audio and queue the movie.
