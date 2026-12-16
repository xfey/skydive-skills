---
name: raycast-floating-notes
title: "切换悬浮笔记并固定常用页"
description: "让速记窗口悬浮在其他 App 上方，用键盘快速找回常用页。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Raycast Notes", "Floating Notes", "Browse Notes", "Menu Bar", "常用工具"]
sources:
  - title: "Notes · Raycast Manual"
    url: "https://manual.raycast.com/notes"
  - title: "Raycast Notes · Raycast"
    url: "https://www.raycast.com/core-features/notes"
---

# 切换悬浮笔记并固定常用页

让速记窗口悬浮在其他 App 上方，用键盘快速找回常用页。

1. 运行 **Raycast Notes**，即原来的 Floating Notes。同一命令可以显示或隐藏始终置顶的速记窗口。

2. 在主搜索选中该命令，用 `⌘K → Configure Command → Set Hotkey` 录制空闲组合键，例如 `⌃⌥N`。

3. 若希望用鼠标切换，打开 **Settings → Raycast Notes → Show Notes Toggle Button in Menu Bar**。

![Raycast Notes → 显隐悬浮窗口 · ⌘P → 浏览笔记列表 · ⇧⌘P → 固定当前笔记](./assets/diagram.svg)

4. 运行 **Create Note** 或在笔记中按 `⌘N` 新建一页。**Create Daily Note** 会优先打开今天已有的笔记。

5. 按 `⌘P` 打开 **Browse Notes**，用 `⇧⌘P` 把当前笔记固定在列表顶部。在 **Search Notes** 列表中固定用 `⌘.`。

6. 用 `⌘[` 和 `⌘]` 前后切换。开启 **Escape Key Loses Focus** 后，按 Esc 可把焦点交还原 App，同时保留笔记窗口。
