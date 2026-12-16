---
name: reaper-screensets
title: "轨道视图与窗口屏幕集"
description: "分别调用工程内轨道可见性与跨工程窗口布局。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["屏幕集", "轨道视图", "窗口集", "轨道管理器"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 228"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=228"
  - title: "REAPER Videos · Screensets - Part 1 - Windows"
    url: "https://www.reaper.fm/videos.php#HnFVhBhyzkY"
---

# 轨道视图与窗口屏幕集

1. 用 `View > Screensets/Layouts` **⌘E**（**Ctrl+E**）打开面板。`Track views` 的设置保存在当前 `.RPP`。

2. 调好轨高与时间线缩放。在 `View > Track Manager` 分别指定轨道面板与混音器显示哪些轨道。

3. 选槽位点 `Save` 并命名。按需包含可见性和高度。排除水平位置后，切换轨道视图时可保留当前时间位置。

![调用范围](./assets/diagram.svg)

4. 默认 **⇧F4–⇧F6**（**Shift+F4–F6**）保存前三个轨道视图，**F4–F6** 调用。保存到已有槽位会替换该视图。

5. 安排浮动窗口与停靠区，在 `Windows` 页保存全局屏幕集。保存对话框中可选择包含的窗口类型。

6. 按 **⇧F7–⇧F9**（**Shift+F7–F9**）保存前三个窗口集，按 **F7–F9** 调用。也可双击已命名的槽位加载。
