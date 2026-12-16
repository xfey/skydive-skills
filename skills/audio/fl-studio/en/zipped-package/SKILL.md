---
name: fl-studio-zipped-package
title: "Zipped loop packages and project versions"
description: "Archive the FLP with referenced samples and distinguish plugin dependencies from collected media."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Zipped loop package", "Archive", "Save new version"]
sources:
  - title: "Image-Line · Project file formats"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_project.htm"
  - title: "Image-Line · File menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_file.htm"
  - title: "Image-Line · Project general settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/songsettings_settings.htm"
---

# Zipped loop packages and project versions

1. Choose `File > Export > Zipped loop package` or `File > Save as` (**⇧⌘S**, **Ctrl+Shift+S**) and select the zipped project format.

2. The .zip holds the FLP and referenced sample files. Embedded project information preserves patterns, routing and plugin state. Resolve missing samples before packing.

3. Plugin binaries and private instrument libraries still require their own installations. For AU-dependent parts moving to Windows, consolidate the relevant Playlist tracks to audio and include those clips.

![FLP → Sample references · ZIP → Project + samples · Plugins → Install separately](./assets/diagram.svg)

4. Open the package directly with `File > Open` (**⌘O**, **Ctrl+O**). To work from ordinary folders, extract the archive and open the FLP beside its samples.

5. Use Save new version for numbered FLP revisions while editing. Export another package after adding media, since the earlier ZIP retains its original contents.
