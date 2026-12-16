---
name: audacity-envelope
title: "Envelope gain and control points"
description: "Shape reversible level ramps, isolate a dip and render volume automation into samples."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Envelope Tool", "Gain", "Mix and Render"]
sources:
  - title: "Audacity Manual · Envelope Tool"
    url: "https://manual.audacityteam.org/man/envelope_tool.html"
  - title: "Audacity Manual · Tracks Menu: Mix"
    url: "https://manual.audacityteam.org/man/tracks_menu_mix.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Envelope gain and control points

An amplitude envelope varies gain over time. Each point’s upper and lower handles control the same gain.

1. Press **F2** for `Envelope Tool`. Click the track at the start and end of the area to anchor the surrounding level.

2. Add two points inside. Pull them toward the centerline to form a dip. Wider horizontal spacing between adjacent high and low points makes a longer ramp.

3. Use an outer handle to stay within the original amplitude. An inner handle can pull the envelope above unity for a boost.

![Anchor pair Unity gain · Inner pair Four-point dip · Rendered signal Flat envelope](./assets/diagram.svg)

4. Drag a point outside the track to remove it. To insert points close together, create one farther away and slide it into place.

5. **F1** leaves the envelope active during playback. `Tracks > Mix > Mix and Render` writes the gain changes into audio and resets the envelope.
