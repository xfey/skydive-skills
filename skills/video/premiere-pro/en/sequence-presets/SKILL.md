---
name: premiere-pro-sequence-presets
title: "Sequence Presets: Timebase, Frame Geometry and Audio Layout"
description: "Build a reusable sequence preset and distinguish frame rate, timecode display and preview encoding."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["sequence settings", "timebase", "pixel aspect ratio", "tracks"]
sources:
  - title: "Create custom sequence presets in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-sequence/create-a-custom-sequence-preset.html"
  - title: "Adjust sequence settings in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-sequence/sequence-settings-reference.html"
  - title: "Adjust sequence settings in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-sequence/change-sequence-settings.html"
---

# Sequence Presets: Timebase, Frame Geometry and Audio Layout

The sequence defines the editing grid and canvas. Imported clips keep their source interpretation.

1. Press **Cmd+N** (Windows **Ctrl+N**) for **File > New > Sequence**. Select a starting preset. Under **Settings > Editing Mode** choose **Custom** for additional timebase options.

2. **Timebase** sets frames per second. **Display Format** changes the ruler labels. Drop-frame timecode skips frame numbers at specified minute boundaries while preserving actual frames.

3. Set **Frame Size**, **Pixel Aspect Ratio** and **Fields**. Display aspect ratio = width × pixel aspect ratio ÷ height. Progressive media normally uses **No Fields (Progressive Scan)**.

![Independent sequence settings](./assets/controls.svg)

4. In **Tracks** choose the Mix channel layout and initial audio track types. Choose stereo or multichannel for the required output routing before creating the sequence.

5. Choose a codec under **Video Previews** and click **Save Preset**. For an existing sequence use **Sequence > Sequence Settings**. Preview codec and export format are separate settings.
