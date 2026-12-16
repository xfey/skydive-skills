---
name: fl-studio-export-tail
title: "Render range and remainder modes"
description: "Control the export endpoint and decide whether delay and reverb tails extend, stop or wrap."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Leave remainder", "Cut remainder", "Wrap remainder"]
sources:
  - title: "Image-Line · Exporting Audio & MIDI"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_save_export.htm"
  - title: "Image-Line · File menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_file.htm"
---

# Render range and remainder modes

1. Choose `File > Export > Wave file` (**⌘R**, **Ctrl+R**) from the main window and name the file. Mode selects Full song or the current Pattern.

2. Full song honors the Playlist time selection first. Clear that selection for the full arrangement. A marker beyond the last clip can extend the render endpoint.

3. `Leave remainder` continues rendering decays beyond the endpoint. For a long or delayed response, set a later timeline end explicitly to include a quiet gap.

![Leave remainder → Tail extends · Cut remainder → Fixed length · Wrap remainder → Tail at start](./assets/diagram.svg)

4. `Cut remainder` stops at the chosen boundary. Use a defined time selection and this setting when every file needs the same exact duration.

5. `Wrap remainder` mixes trailing effects back into the beginning for a repeating loop. The start now contains the preceding decay and may peak higher. Click Start to render.
