---
name: audition-favorites-batch
title: "Favorites recording and Batch Process exports"
description: "Record a reusable Waveform operation and convert files from multiple folders with one export configuration."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Favorites", "Batch Process", "Export Settings"]
sources:
  - title: "Save and export audio files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
  - title: "Fixed issues in Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/introduction/fixed-issues.html"
  - title: "Adobe Audition CC Help and Tutorials (2015)"
    url: "https://helpx.adobe.com/archive/en/audition/cc/2015/audition_reference.pdf"
---

# Favorites recording and Batch Process exports

A Favorite stores processing steps. Batch Process supplies the file list, naming rules, destination and sample conversion.

1. In Waveform choose `Favorites > Start Recording Favorite`. Apply the effects, fades or amplitude changes in order. Choose **Stop Recording Favorite** and name the macro.

2. For a single effect, store its settings with the star in the effect dialog. For a whole-file macro include **⌘A** (Ctrl+A) before selection-dependent operations.

![Add Files · Multiple source folders · Favorite · Recorded operations · Export · Name · format · rate](./assets/diagram.svg)

3. Open `Window > Batch Process` and **Add Files** from each folder. `File > Save All Audio as Batch Process` adds open files. Choose the recorded **Favorite**.

4. Enable **Export** for new files. In **Export Settings** specify prefix, postfix or template and **Location**. Choose **Same As Source File Location** to keep outputs beside the originals.

5. Set **Format** and **Sample Type > Change**. **New Sample Type** previews conversion per source. Click **Run**. With Export off, processing targets the existing files.
