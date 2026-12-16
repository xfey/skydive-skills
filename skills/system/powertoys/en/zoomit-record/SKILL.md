---
name: powertoys-zoomit-record
title: "Record and trim ZoomIt video or GIF captures"
description: "Select a screen, region or window and configure audio and webcam input."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["ZoomIt", "Recording", "Microphone"]
sources:
  - title: "ZoomIt · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/zoomit"
  - title: "ZoomIt shortcuts · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/sysinternals/downloads/zoomit"
---

# Record and trim ZoomIt video or GIF captures

Select a screen, region or window and configure audio and webcam input.

1. In **PowerToys Settings > ZoomIt > Record**, choose MP4 for sound or GIF for animation. Scaling ranges from 0.1 to 1.0.

2. Toggle system audio and microphone input separately. Select the microphone and enable noise cancellation or mono mixing for its signal.

3. **Ctrl+5** records the full or zoomed screen. **Ctrl+Shift+5** prompts for a region, optionally constrained to 16∶9. **Ctrl+Alt+5** targets the window under the pointer.

![Full screen — Ctrl + 5 → Region — Ctrl + Shift + 5 → Window — Ctrl + Alt + 5](./assets/diagram.svg)

4. Choose the webcam overlay corner in **Record**. During recording **Ctrl+C** toggles the webcam overlay. Unavailable audio sources can drop out while video continues.

5. Stop with **Ctrl+5**. In the trim editor adjust the clip boundaries or append another clip before saving.
