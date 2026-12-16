---
name: capcut-beat-speed-ramp
title: "Land a speed ramp on a drum hit"
description: "Shape a custom speed curve and align its slowest frame with a music marker after retiming."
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

# Land a speed ramp on a drum hit

For a jump shot, put the apex on the kick drum. At 30 fps, footage shot at 60 fps can run at **0.5×** with a different source frame on every output frame.

1. Select the music clip. Pause on the leading edge of the kick waveform and press **M** to mark it. Mark the next strong beat as the exit.
2. Select the video and open `Speed > Curve > Customized` (**Custom** in some builds). Move the playhead to the apex and use **+** to add a point if needed. Drag it down to **0.5×**.
3. Use the adjacent points for **2×** on the way up and **1.5×** on the way down. Leave the two outer points at **1×**. Move the adjacent points closer to the apex for a shorter slow section.

![Five speed points around the apex of a jump](./assets/ramp.svg)

4. Scrub the retimed clip to find the apex again. Drag the whole clip on an upper track until that frame meets the music marker. Keep the soundtrack fixed.
5. If the landing misses the second beat, adjust only the speed point after the apex. Raise it for an earlier landing or lower it for a later one.

![Aligning the apex and landing with two waveform peaks](./assets/beats.svg)
