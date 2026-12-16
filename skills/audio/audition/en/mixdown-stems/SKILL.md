---
name: audition-mixdown-stems
title: "Multitrack Mixdown ranges, stems and output channels"
description: "Select an export range, render separate tracks or buses and map sources to output channels."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Multitrack Mixdown", "Stems", "Mixdown Options", "Media Encoder"]
sources:
  - title: "Save and export audio files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
  - title: "Using video applications alongside Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/video-and-surround-sound/video-applications.html"
  - title: "Editing multichannels files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/importing-recording-and-playing/multichannel-audio-workflow.html"
  - title: "Using the visual keyboard shortcuts and customizing shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/workspace-and-setup/finding-customizing-shortcuts.html"
---

# Multitrack Mixdown ranges, stems and output channels

Range determines the time span. Mixdown Options determines which signals become files. Channel assignments determine their internal layout.

1. Choose `File > Export > Multitrack Mixdown`. **Entire Session** uses the whole timeline. **Time Selection** follows the highlighted span. **Selected Clips** limits the contributing clips.

2. For a reusable export shortcut, find **Entire Session** in `Edit > Keyboard Shortcuts` and check or assign **⌘⇧E** (Ctrl+Shift+E) in the active preset.

![Time Selection · One shared interval · Track or bus stems · Common start and end · Output channels · Route to destination](./assets/diagram.svg)

3. Choose **Mixdown Options > Change**. Select mix outputs or individual tracks and buses for separate files. Use one common range including reverb tails to keep stems aligned.

4. Choose either a summing bus or its member tracks when rebuilding a mix. Including both doubles shared signals. Nonlinear Mix processing can make summed stems differ from a full mix.

5. Set **Format Settings** and **Sample Type** separately. For explicit track-to-channel mapping choose `File > Export > Export with Adobe Media Encoder` and **Change** the default Mix-only routing.
