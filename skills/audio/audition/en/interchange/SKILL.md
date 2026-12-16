---
name: audition-interchange
title: "OMF handles, FCP XML and AAF interchange"
description: "Package timeline edits and source media with a format supported by the receiving application."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["OMF", "FCP XML", "AAF", "Handles"]
sources:
  - title: "Create, open, or import audio files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/importing-recording-and-playing/creating-opening-files.html"
  - title: "Save and export audio files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
  - title: "Export AAF files in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/export-aaf-files.html"
---

# OMF handles, FCP XML and AAF interchange

An interchange file can carry clip positions without reproducing a mixer. Supply rendered stems when the sound depends on routing or effects.

1. Use `File > Open` in Audition for OMF, Premiere Sequence XML or Final Cut Pro XML Interchange. Keep referenced media available to the receiving system.

2. In Multitrack choose `File > Export > OMF`. **Encapsulated** embeds media with a 2 GB file limit. **Referenced** keeps the audio beside the OMF.

![OMF · Embedded or referenced · Trimmed media · Handles on both ends · XML · Timeline references](./assets/diagram.svg)

3. Choose full or trimmed sources under **Media Options**. **Handle Duration** adds audio outside trimmed edges for later fades. Read **Warnings** for omitted elements.

4. `File > Export > FCP XML Interchange Format` can copy associated files. This export reduces clips to mono and excludes overlaps, rack effects, buses, sends and most automation.

5. For **AAF** use the source sequence in Premiere and choose `File > Export > AAF`. Select embedded or separate audio and set handle frames if trimming. Use OMF or supported XML for the Audition leg.
