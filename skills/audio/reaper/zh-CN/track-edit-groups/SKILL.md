---
name: reaper-track-edit-groups
title: "轨道剪辑编组与对象边界匹配"
description: "跨轨同步剃刀选区，限定哪些对象跟随边缘编辑。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["多轨联动", "剃刀编辑", "轨道组管理器"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 129"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=129"
  - title: "REAPER Videos · Track Edit Grouping"
    url: "https://www.reaper.fm/videos.php#nu_eQydFCLg"
  - title: "Cockos · REAPER User Guide 7.86 · p. 130"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=130"
---

# 轨道剪辑编组与对象边界匹配

1. 选中各轨，按 **?** 在 `Main` 运行 `Track: Create new track media/razor editing group for selected tracks`。更换轨道内容后编组仍然有效。

2. 右键点工具栏编组按钮，勾选 `Enable item and track media/razor edit grouping`。按 **⇧⌥G**（**Shift+Alt+G**）可切换开关，保留已有分配。

3. 打开 `View > Track Grouping Matrix`，右键点轨道名。控制轨选 `Media/Razor Edit Lead`，联动轨选 `Media/Razor Edit Follow`。两项都选可双向联动。

![多轨同步剃刀选区](./assets/diagram.svg)

4. 在主控轨上 **⌥ 拖动右键**（**Alt 拖动右键**），跟随轨会出现对应的剃刀选区。拖动选区内部可一起移动这些区间。

5. 编辑对象时右键点编组按钮，选择两端对齐、任一端对齐或包含内部对象。要求两端对齐时，错开的对象不会跟随。

6. 鼠标编辑可影响未选中的跟随对象。执行针对已选对象的动作前，要明确选中所有目标对象。在 `View > Track Group Manager` 管理启用的组。
