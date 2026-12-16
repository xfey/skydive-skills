---
name: davinci-resolve-xml-aaf-roundtrip
title: "XML and AAF conform and round-trip presets"
description: "Conform an interchange timeline against referenced or preloaded media and generate return files for picture or sound."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["XML", "AAF", "conform", "Premiere", "Avid", "Pro Tools"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1178–1182, 1193, 4041–4042"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1178"
---

# XML and AAF conform and round-trip presets

XML and AAF describe edit decisions. The return preset determines which rendered files the new exchange document references.

1. On Edit press **Shift+Cmd+I** (Windows **Shift+Ctrl+I**) or right-click the Media Pool → `Timelines > Import > AAF/EDL/XML/DRT/ADL/OTIO`. Choose the sequence, rate and start timecode.

2. Enable `Automatically import source clips into media pool` to follow referenced paths. For camera originals already in bins, disable it and select the bins to search.

3. Resolve duplicate matches by reel, filename and source timecode. Compare retimes, transitions and transforms to the offline reference. Render unsupported effects in the originating editor.

![Picture and sound interchange presets with their generated file types](./assets/diagram.svg)

4. On Deliver (**Shift+8**) choose `Premiere XML` or `Avid AAF` for picture return. Retain unique filenames, set handles under Video → Advanced Settings and render the timeline.

5. For audio post select `Pro Tools`. Send its automatically generated AAF with the rendered audio and reference video. A separate timeline AAF can still reference the original files.
