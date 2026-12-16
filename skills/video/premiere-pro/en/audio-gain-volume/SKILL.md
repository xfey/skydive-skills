---
name: premiere-pro-audio-gain-volume
title: "Audio Gain and Volume: Peak Normalization, Clip and Track Keyframes"
description: "Set input gain, normalize peaks as a group or per clip and choose where to write volume changes."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Audio Gain", "Normalize Max Peak", "clip volume", "track volume", "keyframes"]
sources:
  - title: "Adjust audio gain in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/adjust-gain-in-audio.html"
  - title: "Adjust track volume in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/adjust-track-volume.html"
  - title: "Premiere keyboard shortcuts"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Audio Gain and Volume: Peak Normalization, Clip and Track Keyframes

Gain offsets the clip’s input level. Clip volume follows the edit. Track volume stays at sequence time.

1. Select timeline audio and press **G** for **Clip > Audio Options > Audio Gain**. Read **Peak Amplitude**. **Set Gain to** replaces the gain value. **Adjust Gain by** adds a relative dB change.

2. **Normalize Max Peak to** applies one gain change to the selection. With peaks of −9 and −15 dB and a target of −3 dB, both gain 6 dB.

3. **Normalize All Peaks to** adjusts each clip independently. The same clips gain 6 and 12 dB. Equal peaks can still have different integrated loudness.

![Peaks after normalization to −3 dB](./assets/controls.svg)

4. Expand the audio track > **Show Keyframes > Clip Keyframes > Volume > Level**. **Cmd-click** (Windows **Ctrl-click**) the line to add points. Drag vertically for level or horizontally for time.

5. Switch to **Track Keyframes > Volume** for a sequence-based envelope. Four points isolate a level change between two ramps. Peak normalization leaves these envelopes intact.
