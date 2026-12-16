---
name: reaper-stretch-markers
title: "伸缩标记与局部变速"
description: "在锚点之间移动起音，控制相邻区间的伸缩分配。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["伸缩标记", "播放速率", "瞬态"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 196"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=196"
  - title: "REAPER Videos · Stretch Markers"
    url: "https://www.reaper.fm/videos.php#rMg_3AI6MKo"
---

# 伸缩标记与局部变速

1. 选中音频对象，定位编辑光标，按 **⇧W**（**Shift+W**）执行 `Item: Add stretch marker at cursor`。

2. 先划出时间选区，右键点对象并选 `Stretch markers > Add stretch markers at time selection` 建立两个锚点。再在中间起音处加第三个标记。

3. 水平拖动中间标记。向右拖会拉长前段、压短后段，外侧锚点以外的内容保持原位。

![移动中间标记](./assets/diagram.svg)

4. 按住 **Shift** 绕过吸附。只修正一个声源时，**⌘ 拖动**（**Ctrl 拖动**）标记可忽略其他已选或编组对象。

5. 垂直拖速率手柄可让区间内的速率渐变。大幅调整时按 **F2** 选择该版本的移调模式和音高保持选项。

6. 按 **?** 在 `Main` 运行 `Item: Snap stretch markers in time selection to grid` 可将选区内标记对齐网格。`Item: Remove all stretch markers` 可移除局部伸缩。
