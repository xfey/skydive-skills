---
name: premiere-pro-translate-caption-tracks
title: "Translate Captions: Language Tracks, Layout and SRT Export"
description: "Translate an existing timed track and manage positioning, styles and sidecar files separately by language."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["translate captions", "bilingual", "SRT", "track style"]
sources:
  - title: "Translate captions in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-captions/translate-captions.html"
  - title: "Create and customize caption styles in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-captions/create-styles-for-captions.html"
  - title: "Export caption tracks in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/export-caption-tracks.html"
---

# Translate Captions: Language Tracks, Layout and SRT Export

Translation creates a new track with the original cue timing. Each track can have its own line breaks and style.

1. Drag a timed SRT from **Project** to the timeline at its intended start. Check a late line against speech. A growing offset points to a timing issue worth fixing before translation.

2. Open **Window > Text**. In **Captions**, activate the source track and click **Translate captions**. Choose the destination language and **Translate**. The cloud service adds a new track.

![Two languages share the same cues](./assets/languages.svg)

3. Use the track eye icons to control visibility. Activate a track for editing in **Text**. Split or rewrap long translations where line lengths differ.

4. Keep the original bottom center. In **Properties > Align and Transform** raise the translation above the tallest original. Use **Redefine Style > All captions on track** on that language alone.

5. Press **Cmd+M** (Windows **Ctrl+M**). Under **Captions** select one language at a time and choose **Create Sidecar File** with SRT format. Use distinct language suffixes for the files.

![Reserve a row for each language](./assets/before-after.png)
