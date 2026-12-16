---
name: keynote-transparent-prores
title: "Transparent movie export with Apple ProRes 4444"
description: "Preserve the alpha channel of animated objects for compositing over other footage."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Apple ProRes 4444", "No Fill", "Advanced Options", "Alpha"]
sources:
  - title: "Export to PowerPoint or another file format in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/export-to-powerpoint-or-another-file-format-tana0d19882a/mac"
  - title: "Change a slide background in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/change-a-slide-background-tan52c1cf827/mac"
  - title: "Reduce a presentation’s file size in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/tand16e52f8w/14.3/mac/1.0"
  - title: "Creating Animated Video Overlays With Keynote · MacMost"
    url: "https://macmost.com/creating-animated-video-overlays-with-keynote.html"
---

# Transparent movie export with Apple ProRes 4444

Preserve the alpha channel of animated objects for compositing over other footage.

1. Select the source slides. In `Format > Background > Standard` choose **No Fill**. Remove any opaque full-slide object, including fixed artwork on the slide layout.

2. Choose `File > Export To > Movie`. Select **Self-Playing** and the desired range, or **Slideshow Recording** to keep captured cues.

3. Set `Resolution > Custom` to match the target frame dimensions. Expand **Advanced Options** and set the frame rate to match the editing timeline.

![No Fill — Transparent canvas · ProRes 4444 — RGB + Alpha · Composite — Video underneath](./assets/diagram.svg)

4. Choose **Apple ProRes 4444** as the movie format and enable transparent slide backgrounds where offered. H.264 cannot carry the alpha channel.

5. Export the movie and place it above video in a compositor. Unfilled pixels reveal the lower layer. A player showing black alone cannot distinguish transparency from black pixels.
