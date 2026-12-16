---
name: reaper-render-queue
title: "渲染队列与工程快照"
description: "把多套输出配置加入队列，工程修改后替换旧任务。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["渲染队列", "预设", "工程快照"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 421"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=421"
  - title: "REAPER Videos · The Render Queue"
    url: "https://www.reaper.fm/videos.php#A9EQGs2mUVc"
---

# 渲染队列与工程快照

1. 按 **⌥⌘R**（**Ctrl+Alt+R**）打开 `File > Render…`。为第一项任务指定来源、范围、输出格式和独立文件名。

2. 用 `Presets` 单独调用格式设置，或连同范围与输出设置一起调用。加载带路径的预设后检查目录。

3. 点 `Add to render queue`。任务保存此刻的工程状态和渲染设置。执行时仍需要能访问外部媒体与插件。

![各任务独立保存设置](./assets/diagram.svg)

4. 更改格式、来源或范围，再加入下一项任务。同目录同扩展名的任务应使用不同后缀。

5. 选 `File > Queued Renders`，或按 **?** 在 `Main` 运行 `File: Open render queue`。混音修改后用 `Remove selected` 移除旧任务，再把新状态加入队列。只保存工程不会更新队列快照。

6. **⌘ 点按**（**Ctrl 点按**）多项后选 `Render selected`，或点 `Render all`。完成的任务会移出队列。路径缺失等问题修复后可重试失败项。
