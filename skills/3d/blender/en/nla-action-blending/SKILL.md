---
name: blender-nla-action-blending
title: "Blend a gesture over a repeating NLA walk"
description: "Repeat an in-place action and fade a second action in and out without freezing the base pose."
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

# Blend a gesture over a repeating NLA walk

Use two actions on the same rig. **Walk** loops in place. **Wave** should key only the upper-body controls it needs.

1. With Walk active, open **Nonlinear Animation** and click **Push Down Action** on the action track. This creates a strip and frees the active action slot.
2. Select the strip. In `N → Strip → Action Clip` confirm the rig’s **Slot** and source range. Set **Repeat 3**, **Playback Scale 1.0**. A scale of **0.8** shortens each stride by 20%.
3. In the NLA Editor place the playhead after Walk, press **Shift+A** and choose **Wave**. Drag Wave onto a track above Walk. Move it with **G** into the middle stride and confirm the correct slot.

![Track order · Wave · upper track · Walk × 3 · base](./assets/setup-nla.svg)

4. Set the upper strip’s **Extrapolation → Nothing** and **Blending → Replace**. Unkeyed leg channels continue to come from Walk.
5. Disable automatic blending and set **Blend In 6**, **Blend Out 6** for a 24-frame gesture. The center reaches full influence.
6. If the walk freezes outside the wave, check for **Hold** extrapolation and an active action above the tracks. Use **Tab** on the selected strip to edit its source, then **Tab** to exit.

![Wave influence · 6 frames in · 6 frames out](./assets/result-blend.svg)
