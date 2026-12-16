---
name: davinci-resolve-audio-transcription-editing
title: "Audio Transcription and text-based timeline editing"
description: "Mark source ranges from words, assemble selections and switch to timeline transcription for synchronized edits."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Studio", "Audio Transcription", "Text Based Editing", "subclip"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 848–862"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=848"
---

# Audio Transcription and text-based timeline editing

In Studio, source transcript selections define media ranges. Timeline mode mirrors editorial operations into the sequence.

1. On Edit (**Shift+4**), select clips in the Media Pool and right-click → `AI Tools > Audio Transcription > Transcribe`. Set the spoken language under **Shift+9** → `Subtitles and Transcription > Transcription Setup` if detection fails.

2. In the transcription window drag across words, click a word and press **X** for a sentence, or triple-click for a paragraph. The selection sets the corresponding In and Out.

3. Right-click selected text → `Edit` to fix spelling without changing audio. `Create Subclip` saves a reusable source range in the Media Pool.

![Word selection sets source marks before insertion and timeline text edits](./assets/diagram.svg)

4. Use `Insert` at the timeline In, `Append` at the end or `Place on Top` for a higher video track.

5. Transcribe the underlying source clips first. Click the Timeline icon in the transcription window. Cut, copy, paste or delete a selected passage here to edit its matching timeline range.
