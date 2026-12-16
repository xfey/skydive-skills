---
name: capcut-scene-detection-selects
title: "Scene detection and range export"
description: "Detect baked-in cuts, repair flash-frame splits and export clean ranges without rebuilding the timeline."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Split scenes, scene detection, selects, In and Out, export]
sources:
  - title: "How To Detect and Split Scenes Automatically in CapCut - Tutorial · How to with Sonny"
    url: "https://www.youtube.com/watch?v=u7RlCus-Eb0"
  - title: "我用剪映3步完成智能镜头分割，高效剪辑必学技巧 · AI Toolbox"
    url: "https://www.youtube.com/watch?v=sWJocdssPcI"
  - title: "【剪映教学】 “片段导出”和“智能分割”功能结合使用，可以快速提取素材，非常快捷方便。 · 老胡油管研究院"
    url: "https://www.youtube.com/watch?v=GxhfK-jKkKc"
  - title: "How Do I Export a Part or Clip of a Video in CapCut?"
    url: "https://www.capcut.com/help/export-clip-of-video"
---

# Scene detection and range export

**Split scenes** detects visual changes in a rendered file. Hard cuts give distinct boundaries. Dissolves contain blended frames that must be trimmed manually.

1. Right-click the long timeline clip and select **Split scenes** or **Auto split scenes**. Let analysis finish before rearranging the pieces.

2. Step across each candidate with **← / →**. For a false split on a camera flash, select the adjacent pieces and **Create compound clip** so they stay together.

![Export shot B from the end of the dissolve to the next cut](./assets/tracks.svg)

3. Add a missed hard cut with **Cmd+B** (Windows **Ctrl+B**) on the first new frame. On a dissolve scrub inward to the first clean frame without a trace of the previous shot.

4. Mark the usable range with **I** and **O** and choose **Export**. Check the marked duration and name the file for the shot. Set both marks again for the next select.
