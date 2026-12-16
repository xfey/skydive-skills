---
name: unity-timeline-signals
title: "Signal Tracks, emitters and receiver reactions"
description: "Connect a marker to an Inspector event and control delivery across seeks and loops."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Timeline", "Signal Track", "Signal Emitter", "Signal Receiver"]
sources:
  - title: "Timeline 1.8 · Use markers and signals for footsteps"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/wf-signals.html"
  - title: "Timeline 1.8 · Add tracks"
    url: "https://docs.unity3d.com/Packages/com.unity.timeline@1.8/manual/trk-add.html"
---

# Signal Tracks, emitters and receiver reactions

**Window → Sequencing → Timeline → + → Signal Track**

Connect a marker to an Inspector event and control delivery across seeks and loops.

- Open a Director instance. Drag the receiving GameObject to the track header and add **Signal Receiver** if prompted.

- Move the playhead to the event time. Use the track's **⋮ → Add Signal Emitter**. Select the marker above the track.

- In Inspector choose **Create Signal** or select an existing asset under **Emit Signal**. Reusing an asset shares identity across markers.

![Emitter Timeline time · Signal Shared asset · Receiver Reactions](./assets/controls.svg)

- On the bound **Signal Receiver** add a reaction for that asset. Drag the target component into the event row and select an exposed function from the dropdown.

- **Retroactive** delivers the signal if playback starts beyond its time. **Emit Once** suppresses repeated delivery of that marker when the Director loops.

- Play across the marker in Play mode. If two instances respond differently, compare Director bindings and receiver reaction lists for the same asset.
