---
name: premiere-pro-aaf-audio-interchange
title: "AAF Export: Channel Breakout, Audio Files and Handles"
description: "Configure linked or rendered AAF audio, preserve clean copies and set trim handles for a mix session."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["AAF", "Pro Tools", "Broadcast Wave", "handles", "mono"]
sources:
  - title: "Export AAF files in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/export-aaf-files.html"
---

# AAF Export: Channel Breakout, Audio Files and Handles

AAF can reference existing media or package newly rendered audio. Merged clips are unsupported, so use their original components.

1. Select the sequence > **File > Export > AAF**. Leave **Breakout to Mono** off to link existing audio with its original channel layout. **Use Tape Sources When Present** supplies reel metadata for relinking.

2. Enable **Breakout to Mono** for rendered mono tracks. Stereo becomes separate L and R. Set **Sample Rate** and **Bits per Sample** to the receiving session, commonly 48 kHz and 24-bit.

3. **Render audio clip effects** bakes processing into the rendered files. **Include clip copies without effects** supplies clean alternatives on separate tracks.

![Rendered audio and trim handles](./assets/controls.svg)

4. Under **Files** choose **Separate Audio** for an accompanying folder or **Embed Audio** for one file. Windows embedded AAF exports over 2 GB fail. **Broadcast Wave** includes iXML metadata.

5. Under **Render** choose **Copy Complete Audio Files** or **Trim Audio Files**. For trimmed media, **Handle Frames** adds frames per end. At 24 fps, 48 frames allow two seconds on each side where available.
