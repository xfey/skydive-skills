---
name: fl-studio-project-files
title: "Project data folders and unused clips"
description: "Collect samples, redirect project recordings and remove unused Audio Clip channels."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Project data folder", "Purge unused audio clips", "FLP"]
sources:
  - title: "Image-Line · Project general settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/songsettings_settings.htm"
  - title: "Image-Line · Tools menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_tools.htm"
  - title: "Image-Line · File menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_file.htm"
---

# Project data folders and unused clips

1. Open `Options > Project general settings > Project data folder`. Choose Store relative to the project file for a folder tied to the FLP name, or Store in the specified folder for a fixed location.

2. Use the save dialog’s Create new project folder to keep recordings, rendered audio and sliced material with the project. File management > Copy retains earlier files at the old location.

3. Choose Copy used samples to the project folder to collect samples referenced from external libraries. A normal FLP can still depend on paths outside its own directory.

![Project folder → Audio and renders · Collect → Copy used samples · Purge → Retain active clips](./assets/diagram.svg)

4. Use `File > Save new version` (**⌘N**, **Ctrl+N**) before cleanup to retain a numbered project version with the previous Channel list.

5. `Tools > Macros > Purge unused audio clips` removes Audio Clip channels with no Playlist placement or note data from the project. It leaves the source files on disk.
