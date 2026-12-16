---
name: obs-studio-scene-transition-overrides
title: "Scene transitions and destination overrides"
description: "Set a default cut, fade or luma wipe and give one destination a different transition."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Scene Transitions", "Transition Override", "Luma Wipe"]
sources:
  - title: "OBS Studio Overview Guide"
    url: "https://obsproject.com/kb/obs-studio-overview"
  - title: "OBS Studio · obs-transitions · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-transitions/data/locale/en-US.ini"
---

# Scene transitions and destination overrides

The `Scene Transitions` dock selects the usual scene switch. An override belongs to the scene being entered, so the reverse trip can look different.

1. Open `Docks > Scene Transitions`. Choose `Cut` for an immediate change or `Fade` for a crossfade. `Duration` sets elapsed time for timed transitions.

2. At 60 fps a 300 ms fade spans about 18 frames. A cut has no intermediate mix, regardless of the duration field.

3. Use + to add `Luma Wipe`. Choose a grayscale `Image` such as `Linear Horizontal`. Luminance determines reveal order, `Invert` reverses it and `Softness` widens the blended edge.

![Five samples from a cut, a fade and a horizontal wipe](./assets/diagram.svg)

4. Right-click the destination in `Scenes` and choose `Transition Override`. Pick the transition and set its duration there. Switching from any other scene into this one now uses that override.

5. Return the override to `None` to inherit the dock selection. In `Studio Mode` use `Transition` to take the cued destination.
