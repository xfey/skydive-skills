---
name: figma-video-player
title: "Video fill interactions and playback state"
description: "Control autoplay, looping, seeking and playback continuity across prototype frames."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [video, playback, Smart animate, media controls]
sources:
  - title: "Use videos in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/8878274530455-Use-videos-in-prototypes"
  - title: "Add images and videos to designs"
    url: "https://help.figma.com/hc/en-us/articles/360040028034-Add-images-and-videos-to-designs"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Video fill interactions and playback state

Figma stores video as a fill. Uploading requires a supported paid plan. Use desktop presentation for playback.

- **Place image/video** — Press **Cmd+Shift+K** (Windows **Ctrl+Shift+K**) and select an H.264 MP4/MOV or VP8 WebM up to 300 MB. Click a shape to replace its fill. Search **Place image/video** in Quick Actions **Cmd+K** (Windows **Ctrl+K**).

- **Prototype → Video** controls initial autoplay, **Loop** and **Sound**. Connect a control directly to the video layer for same-frame playback actions.

- **Play/pause video** and **Mute/unmute video** each support a toggle or a fixed state. Use **Set to specific time** for an absolute timestamp or **Jump forward/backward in time** for a relative offset.

![The playhead can persist across a size change between matching video layers](./assets/video-player.svg)

- On the video layer, use **When video hits** for a timed action or **When video ends** for completion. Disable **Loop** for a single playthrough.

- For **Navigate to → Smart animate**, match the video, layer names and hierarchy. Clear **Reset video state** to continue playback or enable it to restart.
