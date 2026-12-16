---
name: premiere-pro-transcript-rough-cut
title: "Text-Based Editing: Source Selections, Sequence Edits and Pauses"
description: "Insert media by selecting words and ripple-edit the sequence through its linked transcript."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Text-Based Editing", "transcription", "pauses", "insert"]
sources:
  - title: "Transcribe individual source files in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/edit-video-using-text-based-editing/transcribe-individual-source-files.html"
  - title: "Add clips using Text-Based Editing in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/edit-video-using-text-based-editing/add-clips-to-the-timeline-using-text-based-editing.html"
  - title: "Edit sequences using Text-Based Editing in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/edit-video-using-text-based-editing/edit-sequences-using-text-based-editing.html"
  - title: "Detect and delete pauses in transcripts in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/edit-video-using-text-based-editing/detect-and-delete-pauses-in-transcripts.html"
---

# Text-Based Editing: Source Selections, Sequence Edits and Pauses

Source selections mark media ranges. Editing a dynamic sequence transcript can move or remove the corresponding audio and video.

1. Choose **Window > Workspaces > Text-Based Editing**. Double-click a Project item. In **Text** choose **Transcribe**, set **Language** and enable **Speaker labeling** to distinguish speakers.

2. Set the sequence insertion point. In the source **Transcript** search for words, select the range and choose **Insert** to edit the corresponding media into patched tracks.

![Select words to insert their media](./assets/assembly.svg)

3. Focus the timeline to show the sequence transcript. Cut selected text with **Cmd+X** (Windows **Ctrl+X**) and paste at another boundary with **Cmd+V** (Windows **Ctrl+V**).

4. Open the filter menu > **Pauses**. Select a gap and use **Delete** for ripple removal. Neighboring clips close the gap on affected tracks.

5. If one syllable is clipped, roll the timeline cut with **N**. Double-click a misspelled word to correct the text only. A static transcript cannot drive these media edits.

![Ripple a pause out of the sequence](./assets/remove-pause.svg)
