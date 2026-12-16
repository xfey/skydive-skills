---
name: audition-speech-alignment
title: "Automatic Speech Alignment for ADR"
description: "Fit replacement dialogue to reference timing and distinguish a constant offset from changing syllable spacing."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Automatic Speech Alignment", "ADR", "Reference Clip"]
sources:
  - title: "Understand how to edit and arrange clips | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/arranging-editing-multitrack-clips.html"
  - title: "Import & work with video clips in Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/video-and-surround-sound/importing-video-video-clips.html"
  - title: "Adobe Audition CC Help and Tutorials (2015)"
    url: "https://helpx.adobe.com/archive/en/audition/cc/2015/audition_reference.pdf"
---

# Automatic Speech Alignment for ADR

Alignment compares the timing of two readings of the same words. It needs a clearly identifiable guide and replacement.

1. Place the guide and replacement on separate tracks in Multitrack. Trim to matching phrases. Keep both clips overlapping near the intended start.

2. For a uniform offset, move the entire take. If syllables drift, select the guide, then **⌘**-click (Ctrl-click) the replacement and choose `Clip > Automatic Speech Alignment`.

![Reference clip · Original timing · ADR clip · Uneven offsets · Aligned take · Matched onsets](./assets/diagram.svg)

3. Set the original production sound as **Reference Clip** and the replacement as the clip to align. Choose the cleanest channel for comparison when the dialog offers a channel choice.

4. Run alignment and play the aligned result against picture in `Window > Video`. Mute the guide when listening to the replacement alone.

5. If extra words shift everything after them, split both clips at matching pauses and align the shorter pairs. Preserve the original session positions of the guides.
