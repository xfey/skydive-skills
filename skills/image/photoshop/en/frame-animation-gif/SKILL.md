---
name: photoshop-frame-animation-gif
title: "Timeline frame animation, tweening and GIF loop timing"
description: "Interpolate layer properties, set frame delays and calculate loop duration without duplicating endpoints."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [frame animation, tween, GIF, Timeline, loop]
sources:
  - title: "Create frame-based animations in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/add-video-and-animation/create-animation-frames/create-frame-based-animations.html"
  - title: "Create frames using tweening in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/add-video-and-animation/create-animation-frames/create-frames-using-tweening.html"
  - title: "Set delay time in frame animations in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/add-video-and-animation/create-animation-frames/specify-a-delay-time-in-frame-animations.html"
  - title: "Enhance animation frames in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/save-and-export/export-files-to-different-formats/enhance-animation-frames.html"
---

# Timeline frame animation, tweening and GIF loop timing

A frame stores layer states. Total loop duration is the sum of frame delays. For a constant delay **d** across **N** frames, one cycle lasts **N × d**.

1. Open `Window > Timeline`. Choose **Create Frame Animation** in the center menu and click the button. Put independently animated elements on separate layers.
2. Click **Duplicate Selected Frames**. Change **Position**, **Opacity** or layer effects on the second frame. Select the two adjacent frames and click **Tween**.
3. Set **Frames to Add** and choose **All Layers** or **Selected Layers**. Enable only the properties to interpolate. For the return transition select the last frame alone and use **Tween With > First Frame**.

![Position by frame · Frames 1–7, Frames 7–12, Return to 1](./assets/diagram.svg)

4. With two endpoints and **5** added frames each way, the loop has **12** frames. Select all frames and set **0.08 s** for a **0.96 s** cycle. Choose **Forever** to repeat.
5. Choose `File > Export > Save for Web (Legacy)`. Pick **GIF**, try **32 colors** for a flat graphic, and preview the loop before saving.

![Loop timing · End poses, In-between frames, Cycle](./assets/settings.svg)
