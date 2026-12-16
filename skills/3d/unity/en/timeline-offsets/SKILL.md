---
name: unity-timeline-offsets
title: "Timeline track offsets, clip matching and extrapolation"
description: "Align root trajectories at a cut and determine which animation fills a gap."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Animation Track", "Track Offsets", "Match Offsets", "Extrapolation"]
sources:
  - title: "Timeline 1.8 · Animation track properties"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/insp-trk-anim.html"
  - title: "Timeline 1.8 · Match clip offsets"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/clip-match.html"
  - title: "Timeline 1.8 · Set Gap Extrapolation"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/clip-gap-extrap.html"
---

# Timeline track offsets, clip matching and extrapolation

**Window → Sequencing → Timeline → Animation Track**

Align root trajectories at a cut and determine which animation fills a gap.

- Select the track header to reveal **Track Offsets** in Inspector. Select a clip body instead for per-clip offsets.

- **Apply Transform Offsets** starts from a specified Position and Rotation. **Apply Scene Offsets** starts relative to the bound object's current scene pose.

- Set **Default Offset Match Fields** on the track. Include only axes that should match, excluding intentional height or heading changes.

![Match Join roots · Blend Overlap · Hold Fill gap](./assets/controls.svg)

- Right-click the incoming clip and choose **Match Offsets to Previous Clip**. Inspect its start against the preceding end before adding overlap.

- Overlap clips on the same track to blend their weights. For gaps inspect **Post-Extrapolate** on the earlier clip and **Pre-Extrapolate** on the later one.

- **Hold** freezes an endpoint. **Loop** repeats and **Ping Pong** reverses each cycle. Set the earlier post mode to **None** to let the next pre mode fill the gap.
