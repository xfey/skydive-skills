---
name: powerpoint-video-bookmarks
title: "Video start modes, bookmarks and triggered playback"
description: "Start a video from a shape or synchronize a slide effect to a point on the video timeline."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Video, Playback, Add Bookmark, Trigger, Play]
sources:
  - title: "Insert and play a video file from your computer | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/insert-and-play-a-video-file-from-your-computer"
  - title: "Add bookmarks to points of interest in audio and video clips | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/add-bookmarks-to-points-of-interest-in-audio-and-video-clips"
  - title: "Trigger an animation effect | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/trigger-an-animation-effect"
  - title: "Trim a video, music clip, or sound clip in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/trim-a-video-music-clip-or-sound-clip-in-powerpoint"
---

# Video start modes, bookmarks and triggered playback

Insert a local H.264/AAC MP4 via `Insert > Video`. Under `Playback > Start`, **In Click Sequence** uses the next advance, **Automatically** follows prior steps and **When Clicked On** waits for the video itself.

1. To launch from a separate button, select the video’s **Play** effect in **Animation Pane**. On Windows add it via `Animations > Add Animation > Media > Play` if absent. Set `Trigger > On Click of` to the button.

2. For a cue inside the clip, pause at the desired frame and choose `Playback > Add Bookmark`. A marker appears on the scrub bar. Select it to **Remove Bookmark**.

![Play · On Bookmark · Animation](./assets/video-bookmarks.svg)

3. Animate the receiving object, select its effect row and choose `Animations > Trigger > On Bookmark`. Pick the video and marker. This fires when playback reaches the marker.

4. On Mac, bookmark triggers require a Microsoft 365 subscription. Online embeds lack local trimming controls. With **Trim Video**, keep the marker inside the retained interval.
