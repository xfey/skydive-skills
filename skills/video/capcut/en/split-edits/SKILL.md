---
name: capcut-split-edits
title: "J and L cuts with detached audio"
description: "Offset picture edits from audio edits using trim handles while keeping the remaining source frames in sync."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [J cut, L cut, Extract audio, trim handles, dialogue]
sources:
  - title: "How to Create J and L Cut Sound Transitions in CapCut PC | Step-by-Step Tutorial · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=MUus7vE8o28"
  - title: "How to Make a J-Cut in CapCut for DeskTop · Presentation Zen"
    url: "https://www.youtube.com/watch?v=71TH0lCWZ64"
  - title: "【剪映专业版2023】强大的剪映\"视音频对齐\"功能，极大提高了多机位/分镜拍摄后期制作的效率。同样适用单机位+独立录音的解决方案。 · 老胡油管研究院"
    url: "https://www.youtube.com/watch?v=mCpI5H__k4Y"
---

# J and L cuts with detached audio

A **J cut** introduces incoming audio early. An **L cut** keeps outgoing audio under the next picture. Both need unused source frames on the picture side you extend.

1. Right-click each shot and choose **Extract audio** (or **Separate audio**). Lock the resulting dialogue tracks. Disable **Main track magnet** and **Auto linkage** for the trim.

2. For a **J cut**, drag the left edge of picture B eight frames right. Extend A to meet it. Audio B now leads picture B by eight frames.

![Audio B starts before picture B and continues past its end](./assets/tracks.svg)

3. For an **L cut**, trim the end of the outgoing picture six frames earlier and extend the incoming picture left by six frames. The outgoing sound continues for those six frames.

4. Drag trim handles only. Moving a whole picture clip breaks lip sync. If a join clicks, give the detached audio a short fade in the pause.
