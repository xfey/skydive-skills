---
name: premiere-pro-audio-crossfades
title: "Audio Crossfades: Constant Gain, Constant Power and Exponential Fade"
description: "Choose a fade law and adjust the overlap at adjacent audio clip boundaries."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["crossfade", "Constant Power", "Constant Gain", "fade handles"]
sources:
  - title: "Apply audio crossfade transitions in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-transitions/audio-crossfade-transitions.html"
  - title: "Create audio crossfades in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-transitions/crossfade-between-audio-clips.html"
  - title: "Premiere keyboard shortcuts"
    url: "https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Audio Crossfades: Constant Gain, Constant Power and Exponential Fade

A crossfade overlaps source audio from both sides of an edit. The curve sets the contribution of each side over time.

1. Trim adjacent clips to leave handles. In **Effects** (**Shift+7**) expand **Audio Transitions > Crossfade** and drag a transition onto the edit.

2. **Constant Gain** changes both amplitudes linearly. Each is at half gain around the midpoint. Unrelated signals can sound quieter there.

3. **Constant Power** uses complementary curves to reduce the midpoint dip for unrelated signals. Closely correlated copies may produce a level bump.

![Amplitude envelopes across an audio edit](./assets/controls.svg)

4. **Exponential Fade** uses curved tapers. Drag onto a single exposed edge for a fade to or from silence. Apply the default at a selected edit with **Shift+Cmd+D** (Windows **Ctrl+Shift+D**).

5. For interactive fades, expand the audio track and drag an upper corner fade handle across the neighboring clip. Hold **Shift** to adjust just one side.
