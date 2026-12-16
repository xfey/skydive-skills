---
name: audition-editor-modes
title: "Waveform edits and Multitrack references"
description: "Choose where to edit shared media and trace a clip back to its source."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Waveform", "Multitrack", "SESX"]
sources:
  - title: "Using Audition to view, zoom, and navigate audio | Audition"
    url: "https://helpx.adobe.com/audition/desktop/workspace-and-setup/viewing-zooming-navigating-audio.html"
  - title: "Create, open, or import audio files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/importing-recording-and-playing/creating-opening-files.html"
  - title: "Understand how to edit and arrange clips | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/arranging-editing-multitrack-clips.html"
  - title: "Learn and understand the default keyboard shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Waveform edits and Multitrack references

Each clip refers to a range in a source file. Several clips can read the same samples.

1. Press **1** to switch editors or choose `View > Waveform Editor` or `Multitrack Editor`. Double-click a multitrack clip to open its file in Waveform.

2. **Waveform** editing is destructive at the sample level. Undo remains available during editing. Saving back to the source makes the change permanent for all references.

![Waveform · Source samples · Multitrack · Clip positions · .sesx · Mixdown · New audio file](./assets/diagram.svg)

3. **Multitrack** stores trims, positions, effects and envelopes in a non-destructive `.sesx` XML session. Keep the linked media with it.

4. With the Move tool, right-drag a clip and choose **Copy Unique Here** for independent edits. **Option**-drag (Alt-drag) the header for a shared reference.

5. Right-drag the time ruler to frame a range. Use **⌘←/→** (Ctrl+Left/Right) to jump between clip edges, selection edges and markers.
