---
name: unreal-engine-camera-cuts
title: "Camera Cut sections, blends and viewport lock"
description: "Define the active camera over time and preview the cut used by the renderer."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Camera Cuts", "Can Blend", "Lock Viewport"]
sources:
  - title: "Epic Games · Cinematic Camera Cut Track in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-camera-cut-track-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Cinematic Cameras in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-cameras-in-unreal-engine?application_version=5.5"
---

# Camera Cut sections, blends and viewport lock

**Sequencer → + Track → Camera Cut Track**

Define the active camera over time and preview the cut used by the renderer.

- Use the toolbar camera button to create and bind a Cine Camera. For existing cameras drag them from the Outliner into Sequencer.

- Position the playhead and choose **+ Camera** on Camera Cuts. Pick a binding. Repeat at the next cut with another camera.

- Drag the shared boundary to retime a cut. Extend sections over the full playback range to avoid an unintended fallback view.

![Bind / Camera · Boundary / Hard cut · Overlap / Blend](./assets/controls.svg)

- Click **Lock Viewport to Camera Cuts** on the track to preview the active camera. Unlock it before navigating independently.

- Right-click the track → **Can Blend**. Overlap section edges to blend camera transforms and properties. Shorten the overlap for a faster transition.
