---
name: blender-nla-action-blending
title: "NLA action slots, strip repetition and blend ranges"
description: "Combine repeating and partial actions by controlling channel coverage, strip influence and extrapolation."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["NLA", "Action", "Push Down", "strip blending", "animation"]
sources:
  - title: "Blender 4.5 · Strips"
    url: "https://docs.blender.org/manual/en/4.5/editors/nla/strips.html"
  - title: "Blender 4.5 · Sidebar"
    url: "https://docs.blender.org/manual/en/4.5/editors/nla/sidebar.html"
  - title: "Blender 4.5 · Tracks"
    url: "https://docs.blender.org/manual/en/4.5/editors/nla/tracks.html"
  - title: "Blender 4.5 · Actions"
    url: "https://docs.blender.org/manual/en/4.5/animation/actions.html"
  - title: "Blender 5.0 · Sidebar"
    url: "https://docs.blender.org/manual/en/5.0/editors/nla/sidebar.html"
---

# NLA action slots, strip repetition and blend ranges

Tracks evaluate from bottom to top. An upper strip can replace keyed channels while preserving motion on other channels.

- In **Nonlinear Animation** click **Push Down Action** on the active action track to create a strip and clear the active action.

- In **N → Strip → Action Clip** confirm the **Slot** and source range. Duration equals source span × **Repeat** × **Playback Scale**. A scale of **0.8** shortens each repetition by 20%.

- Use **Shift+A** over an empty interval to add another action. Move it with **G** onto a higher track and align its overlap with the repeating strip.

![Track order · Partial action · Base × 3](./assets/setup-nla.svg)

- For a temporary override choose **Blending → Replace** and **Extrapolation → Nothing**. Hold extends the boundary pose outside the strip.

- Disable automatic blending. On a 24-frame strip **Blend In 6** and **Blend Out 6** leave 12 frames at full influence.

- Check the active action above the tracks if lower keys appear overridden. Press **Tab** on a strip to edit its source and **Tab** again to exit.

![Strip influence · 6 frames in · 6 frames out](./assets/result-blend.svg)
