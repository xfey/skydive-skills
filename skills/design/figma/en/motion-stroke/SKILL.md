---
name: figma-motion-stroke
title: "Figma Motion path trim and stroke keyframes"
description: "Animate the visible interval of a stroke with independent start and end keyframes and export its timeline."
app: figma
app_name: "Figma"
app_version: "2026+"
category: design
lang: en
os: [macos, windows]
tags: [Figma Motion, path trim, keyframes, animated GIF]
sources:
  - title: "Animate strokes with path trim"
    url: "https://help.figma.com/hc/en-us/articles/42200302811927-Animate-strokes-with-path-trim"
  - title: "Motion design fundamentals: Create a bouncy square animation"
    url: "https://help.figma.com/hc/en-us/articles/41295979657623-Motion-design-fundamentals-Create-a-bouncy-square-animation"
  - title: "Export animations from Figma"
    url: "https://help.figma.com/hc/en-us/articles/41307983648407-Export-animations-from-Figma"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# Figma Motion path trim and stroke keyframes

**Path trim** in Figma Motion beta requires a center-positioned stroke. Path direction determines which end appears first.

- For a standalone path, use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Frame selection** before switching to Motion. Select a vector path inside a frame and set **Stroke → Center**. Switch the toolbar to **Motion**. **Animations → Path** provides presets for open paths.

- For open or closed paths, place the playhead at the start. Under **Stroke** click **Add keyframe** beside **Path trim start** or **Path trim end**.

- Values run from **0% to 100%** along the path. Keep Start at zero and animate End from zero to 100% for a reveal. Advance Start to erase the beginning.

![The endpoint reaches 100% halfway along the timeline and holds](./assets/motion-stroke.svg)

- Move the playhead before changing the percentage to create another keyframe. Extend **Duration** past the final keyframe to hold the result. Press **Space** to preview.

- Select the top-level frame and open **Export → Animated**. Choose the format and frame rate. **GIF** adds a **Loop** option. Click **Export** and download the result.
