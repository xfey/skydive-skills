---
name: pages-reduce-file-size
title: "Reduce File Size and media conversion"
description: "Balance image resolution, video compatibility and reversible trimming in an output copy."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Reduce File Size", "HEVC", "H.264", "Reduce a Copy"]
sources:
  - title: "Reduce a document’s file size in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/reduce-the-document-file-size-tan0a3e805bf/16.0/mac/1.0"
  - title: "Edit video and audio in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/edit-video-and-audio-tan5c3a11718/16.0/mac/1.0"
---

# Reduce File Size and media conversion

Balance image resolution, video compatibility and reversible trimming in an output copy.

1. Choose `File > Reduce File Size`. Image downsampling targets the resolution used on the page. Large originals placed at small sizes offer more savings but leave less detail for future enlargement.

2. **Remove trimmed parts of movies and audio** discards the parts outside the current trim handles. This removes the ability to extend those clips back into the discarded regions.

3. Choose **Most compatible (H.264)** for broader playback or **High efficiency (HEVC)** for smaller files on supported systems. The latter requires hardware encoding support.

![Images — Placed resolution · Movies — Compatibility · HEVC — Higher compression](./assets/diagram.svg)

4. **Preserve original format** leaves movie codecs unchanged. **Movie Quality** caps resolution without upscaling smaller movies. Some conversion combinations can increase size.

5. **Reduce a Copy** saves a separately named document with these changes. **Reduce This File** applies the reduction to the current document.
