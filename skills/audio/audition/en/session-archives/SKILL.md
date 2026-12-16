---
name: audition-session-archives
title: "Session templates and portable SESX archives"
description: "Reuse mixer layouts and package source media with a session for transfer or later edits."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Session as Template", "Save All", "Save Copies of Associated Files"]
sources:
  - title: "Save and export audio files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
  - title: "Create, open, or import audio files in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/importing-recording-and-playing/creating-opening-files.html"
  - title: "Using video applications alongside Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/video-and-surround-sound/video-applications.html"
---

# Session templates and portable SESX archives

A template can include clips. A saved SESX contains references. A portable copy includes the referenced audio alongside it.

1. Prepare the track layout, buses and rack presets. Remove clips that should vary between sessions. Choose `File > Export > Session as Template`.

2. Choose `File > New > Multitrack Session` and select the saved **Template**. Existing template clips retain their media dependencies.

![Template · Tracks and effects · Save All · SESX + audio files · Session archive · Copy associated files](./assets/diagram.svg)

3. Use **⌘S** (Ctrl+S) for the active session or `File > Save All` to save the session and changed audio files at their current locations.

4. For a portable copy choose `File > Export > Session` and enable **Save Copies of Associated Files**. Open **Options** to convert source formats or sample types together.

5. Under **Media Options** keep complete sources for later slip edits or trim to used sections. **Handle Duration** adds up to ten seconds per end where media exists.
