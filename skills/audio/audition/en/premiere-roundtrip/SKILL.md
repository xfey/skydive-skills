---
name: audition-premiere-roundtrip
title: "Premiere clip and sequence round-trips"
description: "Send one rendered clip or an editable sequence to Audition and return a mix or aligned stems."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Premiere", "Edit in Adobe Audition", "Dynamic Link", "Stems"]
sources:
  - title: "Edit Premiere audio clips in Audition | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/edit-premiere-audio-clips-in-audition.html"
  - title: "Edit Premiere sequences in Audition | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/edit-premiere-sequences-in-audition.html"
  - title: "Using video applications alongside Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/video-and-surround-sound/video-applications.html"
---

# Premiere clip and sequence round-trips

Saving a rendered clip updates its timeline reference. A sequence opens as a separate multitrack session with its own return command.

1. In Premiere choose `Edit > Edit in Adobe Audition > Clip`. **Edit Clip in Adobe Audition** renders a replacement waveform and preserves the source. Edit in Waveform and press **⌘S** (Ctrl+S) to update Premiere.

2. For a multitrack transfer select the sequence and choose `Edit > Edit in Adobe Audition > Sequence`. Set **Path** and **Selection** to the entire sequence or sequence In/Out.

![Clip · Rendered WAV → Save · Sequence · Multitrack session · Export to Premiere · Full-length stems](./assets/diagram.svg)

3. Choose **Send through Dynamic Link** for picture, **Export DV Preview Video** for a rendered reference or **None** for audio only. **Audio Handles** adds editable media at each end.

4. In Audition choose `Multitrack > Export to Adobe Premiere`. Pick **Export each track or bus as a stem** for full-length layers or **Mixdown Session To** for one file.

5. Enable **Open in Adobe Premiere** or import the exported XML there. In **Copy Adobe Audition Tracks**, set **Copy to Active Sequence** to the first destination track.
