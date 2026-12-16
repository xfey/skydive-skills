---
name: premiere-pro-track-mixer-automation
title: "Audio Track Mixer: Read, Write, Touch and Latch"
description: "Control when track automation starts writing and what happens after releasing a fader."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Audio Track Mixer", "automation", "Touch", "Latch", "Write"]
sources:
  - title: "Audio Track Mixer automation modes in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/audio-track-mixer-automation-modes.html"
  - title: "Adjust track volume in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/adjust-track-volume.html"
  - title: "Set audio effects as pre-fade or post-fade in Adobe Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/designate-a-track-effect-as-pre-fade-or-post-fade.html"
  - title: "Set automation modes for Audio Clip Mixer in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/apply-audio-effects/set-automation-modes-for-audio-clip-mixer.html"
---

# Audio Track Mixer: Read, Write, Touch and Latch

Track automation writes at the playhead during playback. Its keyframes stay on the track when a clip moves.

1. Press **Shift+6** for **Window > Audio Track Mixer**. Choose an automation mode at the top of the required strip. **Off** ignores the curve and **Read** follows it.

2. **Write** starts writing enabled parameters as soon as playback starts, even before the first fader move. Existing values in the pass can be overwritten.

3. **Touch** reads until a control moves, writes while held and returns toward the earlier curve after release. **Automatch Time** controls the return interval.

![Level after the fader is released](./assets/controls.svg)

4. **Latch** also waits for movement, then keeps writing the last value after release until playback stops. Return to **Read** to play the result.

5. Expand the track > **Show Keyframes > Track Keyframes > Volume** to edit the pass. To record automation that moves with clips, open **Audio Clip Mixer** (**Shift+9**), enable keyframe writing and choose **Keyframe Mode Touch** or **Keyframe Mode Latch** from its menu.
