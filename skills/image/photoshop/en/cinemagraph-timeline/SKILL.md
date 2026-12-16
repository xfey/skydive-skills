---
name: photoshop-cinemagraph-timeline
title: "Cinemagraph loops with Timeline keyframes and a still mask"
description: "Crossfade two offset video tracks, restrict motion with a still layer and render a seamless work area."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [cinemagraph, video timeline, keyframes, crossfade]
sources:
  - title: "Create timeline animations in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/add-video-and-animation/use-keyframes/create-timeline-animation-workflow.html"
  - title: "Animate layer properties in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/add-video-and-animation/use-keyframes/overview-of-animating-layer-properties.html"
  - title: "Export video files and image sequences in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/save-and-export/export-files-to-different-formats/export-video-files-or-image-sequences.html"
  - title: "Make a Cinemagraph from a video in Photoshop, & animated gif tutorial - PhotoshopCAFE"
    url: "https://photoshopcafe.com/tutorials/make-a-cinemagraph-from-a-video-in-photoshop-animated-gif-tutorial/"
---

# Cinemagraph loops with Timeline keyframes and a still mask

For a fixed-camera clip of duration **T**, reserve **d** for the overlap, shorter than half the clip. The loop lasts **T − d**. The diagram uses **5 s** and **1 s**.

1. Open the clip and `Window > Timeline`. Duplicate the video layer with **Cmd+J** (Windows **Ctrl+J**). Move the copy to a separate track above the original by dragging it out of the video group in **Layers**.
2. Trim the first **d** seconds off the lower track and slide it to the timeline start. Keep only the first **d** seconds on the upper track. Align the right edges of both tracks.
3. Expand the upper track. At its first frame set **Opacity 0%** and click the stopwatch. Move to its last frame and set **100%**. Photoshop adds a second keyframe and interpolates between them.

![Four-second loop · Source 1–5 s, Fade in 0–1 s, Motion revealed](./assets/diagram.svg)

4. Return to the start, select the top layer and stamp visible with **Shift+Option+Cmd+E** (Windows **Shift+Alt+Ctrl+E**). Extend this still over both tracks for the entire loop. Add a white mask and paint black only where motion should show.
5. Set the work area to the combined duration, excluding any duplicate end frame. Use `File > Export > Render Video` with **Range > Work Area**. Playback software controls repetition.

![Timeline tracks · Masked still, Upper video, Lower video](./assets/settings.svg)
