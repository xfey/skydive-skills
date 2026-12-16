---
name: ableton-live-export-stems
title: "Export Audio/Video and aligned stems"
description: "Choose Main, individual or selected post-fader outputs and control shared processing in stem renders."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Export Audio/Video", "Stems", "Rendered Track"]
sources:
  - title: "Ableton · Live 12 · Managing Files and Sets"
    url: "https://www.ableton.com/en/live-manual/12/managing-files-and-sets/#exporting-audio-and-video"
  - title: "Ableton · Live 12 · Session View"
    url: "https://www.ableton.com/en/live-manual/12/session-view/"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Export Audio/Video and aligned stems

Export follows audible playback, including Session overrides. For timeline-only output use `Back to Arrangement` (**F10**) first.

1. Select the Arrangement time span, including tails, and select tracks as needed. Open `File > Export Audio/Video` with **⇧⌘R** (**Ctrl+Shift+R**).

2. Check `Render Start` and `Render Length`. Under `Rendered Track` choose `Main` (formerly Master) for the post-fader mix or a named track for its own output.

3. `All Individual Tracks` writes aligned post-fader files for audio-producing tracks, including returns. `Selected Tracks Only` restricts this to the prior selection.

![Rendered Track choices](./assets/diagram.svg)

4. `Include Return and Main Effects` prints shared processing into individual renders. Avoid summing wet stems with duplicate returns or adding group outputs over their members.

5. Keep `Normalize` off for original level relationships. `Create Video` requires an Arrangement video clip and produces video alongside audio.
