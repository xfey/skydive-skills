---
name: reaper-ripple-editing
title: "波纹编辑范围与时间线联动"
description: "单轨消除空隙，或让编排、标记与速度变化一起移动。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["波纹编辑", "速度图", "标记"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 139"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=139"
  - title: "REAPER Videos · Ripple Editing"
    url: "https://www.reaper.fm/videos.php#rXwrW5Dc9nE"
---

# 波纹编辑范围与时间线联动

1. 右键点波纹编辑按钮选择模式。**⌥P**（**Alt+P**）依次切换关闭、单轨、全轨。工具栏图标显示当前范围。

2. 关闭波纹时删除整个对象，原时段留空。移动时只影响选区和联动对象。

3. `Ripple edit per-track` 移动受影响轨道上的后续对象。删除两秒长的对象后，该轨后续对象提前两秒。

![删除中间对象](./assets/diagram.svg)

4. `Ripple edit all tracks` 将移动扩展到所有轨道，包括没有选中对象的轨道。这样后续各声部仍能对齐。

5. 在 `Options > Ripple edit settings` 中分别检查 `Ripple all affects regions/markers` 和 `Ripple all affects tempo map`，决定区域和标记、速度图是否联动。

6. 在 **?** 的 `Main` 给 `Set ripple editing off` 分配快捷键。无论初始模式如何，都能一键关闭波纹编辑。
