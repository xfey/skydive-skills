---
name: reaper-snap-offset
title: "网格吸附与对象吸附偏移"
description: "把对象内部的瞬态对齐网格，保留起音前的素材。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["吸附", "网格", "吸附偏移"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 141"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=141"
  - title: "REAPER Videos · The Snap Offset"
    url: "https://www.reaper.fm/videos.php#x4Snx3xV-cA"
---

# 网格吸附与对象吸附偏移

1. 右键点磁铁按钮或按 **⌥L**（**Alt+L**）打开 `Snap/Grid Settings`。按 **⌥S**（**Alt+S**）切换吸附。

2. 设定网格分度。4/4 拍下，1/8 网格把每小节均分成八份。启用网格线吸附，并选择是否让吸附跟随网格可见性。

3. 以像素调节吸附距离。放大后，同样像素覆盖的时间变短。只想对齐网格时，关闭其他对象边缘等吸附目标。

![以瞬态为吸附点](./assets/diagram.svg)

4. 选中对象，把编辑光标放在起音处。按 **?** 在 `Main` 运行 `Item: Set snap offset to cursor`。

5. 拖动对象主体，偏移标记会吸附到网格线，前导素材留在左侧。拖动时按住 **Shift** 可临时绕过吸附。

6. 按 **F2** 把 `Snap offset` 归零，恢复按对象开头吸附。`Start in source` 不会改变。
