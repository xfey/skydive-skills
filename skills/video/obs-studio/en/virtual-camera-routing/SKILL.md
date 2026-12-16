---
name: obs-studio-virtual-camera-routing
title: "Virtual Camera output selection"
description: "Route Program, Preview, one scene or one source to a camera consumer independently of the stream."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Virtual Camera", "Output Type", "Output Selection"]
sources:
  - title: "Virtual Camera Guide"
    url: "https://obsproject.com/kb/virtual-camera-guide"
  - title: "Virtual Camera Troubleshooting"
    url: "https://obsproject.com/kb/virtual-camera-troubleshooting"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Virtual Camera output selection

The virtual camera supplies video to another application. The receiving application selects its microphone separately.

1. Where supported, use the gear beside `Controls > Start Virtual Camera`. In `Configure Virtual Camera` open `Output Type`. Stop the camera before changing the feed if the receiving application cannot handle a restart.

2. `Program (Default)` follows the regular program output, including scene transitions. In `Studio Mode` the matching live pane is labeled `Program`.

3. `Preview` exposes the cued scene in Studio Mode. A viewer can see edits before the transition, making this suitable for a separate rehearsal feed.

![The virtual camera selects one of four feeds with Program as default](./assets/diagram.svg)

4. Choose `Scene` or `Source` and use `Output Selection` to pin one composition or input. A source feed excludes other scene layers and their placement transforms.

5. Click `Start Virtual Camera` and select the OBS camera in the receiving app. Linux requires a compatible v4l2loopback device. `Stop Virtual Camera` ends the camera feed independently of recording.
