---
name: davinci-resolve-steady-clone-paint
title: "Paint out a tracking marker on a moving surface"
description: "Steady a textured plane, clone neighboring pixels and invert the tracked transform to restore motion."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Fusion, Paint, Clone, Planar Tracker, cleanup]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Visual Effects Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 81 · Paint, pp. 1713–1718"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Paint out a tracking marker on a moving surface

A moving sign with a small tape mark works well. Choose a patch with matching grain and the same light falloff.

1. In `Fusion` select `MediaIn1`, press **Shift+Space**, add `Planar Tracker`. On a clear reference frame click `Set`. Outline fixed sign texture around the tape and set `Motion Type > Perspective`.
2. Run `Track to End`, `Go`, `Track to Start`. Switch `Operation Mode` to `Steady`. Scrub the clip with the tracker in viewer **1**. The patch should stay under a stationary cursor.
3. Insert `Paint` after the tracker. In the viewer select `Stroke` and in `Inspector > Apply Controls` choose `Clone`. Use a soft brush slightly wider than the mark.

![Clone from a matching offset on the stabilized sign](./assets/sample.svg)

4. **Option-click** (Windows **Alt-click**) clean texture beside the tape and paint a short stroke. If an obvious pattern repeats, sample again from the other side.
5. Copy the analyzed tracker with **Cmd+C** (Windows **Ctrl+C**). Select Paint and paste with **Cmd+V** (Windows **Ctrl+V**) after Paint and before `MediaOut1`. On the copy only enable `Invert Steady Transform`. Review at both ends for edge gaps.

![Matching tracker transforms surround the paint stroke](./assets/steady.svg)
