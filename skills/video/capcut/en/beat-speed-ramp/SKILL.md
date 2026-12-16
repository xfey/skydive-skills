---
name: capcut-beat-speed-ramp
title: "Custom speed curves and beat alignment"
description: "Set speed and duration with custom curve points, then align two retimed frames to fixed audio markers."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [speed ramp, velocity, beat sync, Custom, slow motion]
sources:
  - title: "How to Do Velocity on CapCut and Make Your Videos Pop"
    url: "https://www.capcut.com/resource/how-to-do-velocity-on-capcut"
  - title: "Speed Ramping + Beat Sync on CapCut PC · ESHAN EDITZ 2.0"
    url: "https://www.youtube.com/watch?v=5Sl5FuK-vhQ"
  - title: "视频剪辑｜剪映电脑版曲线变速的玩法 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1Nz5VzNEKG/"
---

# Custom speed curves and beat alignment

The vertical axis sets playback speed. The distance between points determines how much source footage the speed change covers. Retiming shifts timeline positions.

1. Select the audio clip and press **M** at two beat onsets. Lock the audio track to keep the markers fixed.
2. Open `Speed > Curve > Customized` (**Custom** in some builds). Move the playhead to the first target frame. Click **+** to add a point and drag it down to **0.5×**.
3. Set adjacent points to **2×** and **1.5×** and leave the ends at **1×**. Move the adjacent points inward to shorten the slow section. For 60 fps footage on a 30 fps timeline, **0.5×** still supplies one source frame per output frame.

![Five control points defining acceleration, slow motion and recovery](./assets/ramp.svg)

4. Find the first target frame again with **← / →**. Move the entire video clip on an upper track until that frame meets the first marker.
5. Adjust the speed point between the two target frames. Raise it if the second frame arrives late or lower it if early. Recheck both markers after each change.

![Aligning two retimed frames to fixed beat markers](./assets/beats.svg)
