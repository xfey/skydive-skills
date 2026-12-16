---
name: obs-studio-multiview-projectors
title: "Multiview switching and projector feeds"
description: "Choose a window or full display for a switching grid, a fixed scene or the live program."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Multiview", "Projector", "Multiview Layout"]
sources:
  - title: "Power of Projectors"
    url: "https://obsproject.com/kb/power-of-projectors"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
  - title: "OBS Studio 31.0 · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/UI/data/locale/en-US.ini"
---

# Multiview switching and projector feeds

Multiview follows the scene list. A scene projector stays on its assigned composition through program changes.

1. Open `View > Open Multiview`. Choose a display for fullscreen or `New window`. OBS 31 lists `Multiview (Fullscreen)` and `Multiview (Windowed)` separately.

2. In `Settings > General > Multiview` set `Multiview Layout`. Right-click a scene and clear `Show in Multiview` to omit it from the grid without deleting it.

3. With `Click to switch between scenes` enabled, a tile click cues Preview in `Studio Mode` and switches directly in normal mode. Disable mouse switching for a passive confidence monitor.

![Eight scene tiles below Preview and Program, with a separate projector window](./assets/diagram.svg)

4. Right-click a scene for `Open Scene Projector` or a source for `Open Source Projector`. OBS 31 uses `Fullscreen Projector (Scene)` and `Windowed Projector (Scene)` for scenes. Project the Program pane to follow cuts.

5. Under `Settings > General > Projectors` set `Hide cursor over projectors` and `Save projectors on exit` for a dedicated display.
