---
name: premiere-pro-translate-caption-tracks
title: "Translate captions and lay out two language tracks"
description: "Translate a timed subtitle track, offset the second language and deliver separately timed sidecars."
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

# Translate captions and lay out two language tracks

Keep the original and translation on separate tracks so each language can wrap and export independently.

1. Drag a timed SRT from **Project** to the timeline at its intended start. Check a late line against speech. A growing offset points to a timing issue worth fixing before translation.
2. Open **Window > Text**. In **Captions**, activate the source track and click **Translate captions**. Choose the destination language and **Translate**. The cloud service adds a new track.

![Two languages share the same cues](./assets/languages.svg)

3. Enable both eye icons. Activate the translated track to edit its lines in **Text**. Rejoin broken names and break long translations at a phrase boundary.
4. Keep the original bottom center. In **Properties > Align and Transform** raise the translation above the tallest original. Use **Redefine Style > All captions on track** on that language alone.
5. For separate files press **Cmd+M** (Windows **Ctrl+M**), select one track at a time under **Captions** and export SRT sidecars named with language suffixes, e.g. film.en.srt and film.zh-CN.srt.

![Reserve a row for each language](./assets/before-after.png)
