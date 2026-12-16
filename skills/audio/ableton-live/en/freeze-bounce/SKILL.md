---
name: ableton-live-freeze-bounce
title: "Freeze, Flatten and Bounce Track in Place"
description: "Reduce CPU load reversibly or commit device processing to audio using the appropriate Live 12 command."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Freeze Track", "Flatten", "Bounce Track in Place"]
sources:
  - title: "Ableton · Live 12 · Computer Audio Resources and Strategies"
    url: "https://www.ableton.com/en/live-manual/12/computer-audio-resources-and-strategies/#track-freeze"
  - title: "Ableton · Live 12 · Bounce to Audio"
    url: "https://www.ableton.com/en/live-manual/12/bounce-to-audio/"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
  - title: "Ableton · Live 12.2 release notes"
    url: "https://www.ableton.com/en/release-notes/live-12/#live-122"
---

# Freeze, Flatten and Bounce Track in Place

Freeze caches clip playback. In-place rendering replaces the track. Both Session and Arrangement use the same track.

1. Choose `Edit > Freeze Track` or **⇧⌥⌘F** (**Ctrl+Alt+Shift+F**) on a track with clips. Group, return and Main tracks cannot be frozen.

2. Mixer volume, pan and sends remain adjustable. Use `Unfreeze Track` to change devices. Re-freeze a sidechained processor after changing its trigger, since cached audio cannot follow new input.

3. Frozen Session loops include two passes. Longer unlinked envelopes can change character. Hardware routed through External Instrument or External Audio Effect freezes in real time.

![What remains editable?](./assets/diagram.svg)

4. In **12.0–12.1**, right-click `Freeze and Flatten Track` or `Flatten` on a frozen track. From **12.2**, use `Bounce Track in Place`. The resulting audio has no Unfreeze command.

5. Use `Bounce to New Track` (**⌘B**, **Ctrl+B**) to keep the source and mute the rendered portion. The bounce includes devices before the mixer, leaving fader and sends live.
