---
name: obs-studio-source-visibility-transitions
title: "Source show and hide transitions"
description: "Assign separate entrance and exit effects to one item while the scene stays on air."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Show Transition", "Hide Transition", "Duration"]
sources:
  - title: "Sources Guide"
    url: "https://obsproject.com/kb/sources-guide"
  - title: "OBS Studio · obs-transitions · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-transitions/data/locale/en-US.ini"
---

# Source show and hide transitions

Visibility transitions follow the eye switch of a scene item. They can move one layer while everything below it continues playing.

1. Right-click the item in `Sources`. Under `Show Transition` select `Fade` and set `Duration` to 200 ms for a short entrance.

2. Open `Hide Transition` separately. Choose `Slide` for movement or `Fade` for an opacity change. A 400 ms exit lasts twice as long as the entrance.

3. Toggle the eye, or assign show and hide actions for that item in `Settings > Hotkeys`. The visible interval between effects is controlled by those actions.

![A 200 ms entrance followed by a hold and a 400 ms exit](./assets/diagram.svg)

4. Apply the effect to a group or nested scene item to animate several layers together. Other placements of the same source keep their own settings.

5. Choose `None` on either side for an instantaneous change in that direction. The `Scene Transitions` dock continues to govern whole-scene switches.
