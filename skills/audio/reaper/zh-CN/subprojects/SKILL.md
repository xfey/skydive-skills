---
name: reaper-subprojects
title: "子工程与渲染代理音频"
description: "在独立标签页编辑嵌套 RPP，控制父工程听到的渲染范围。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["子工程", "RPP", "代理音频", "工程标签页"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 236"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=236"
  - title: "Cockos · REAPER User Guide 7.86 · p. 239"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=239"
---

# 子工程与渲染代理音频

1. 在已保存的父工程选轨并定位光标，选 `Insert > New subproject`。时间选区决定初始长度。保存嵌套的 `.RPP`。

2. 要嵌入已有工程，用 `Insert > Media file…` 选择其 `.RPP`。父工程中会出现链接到子工程的媒体对象。

3. 要移入所选轨道，选 `Track > Move tracks to new subproject`。一并选中需要的总线与文件夹父轨。跨越新工程边界的连接会移除。

![嵌套工程回放](./assets/diagram.svg)

4. 双击子工程对象，在标签页中编辑。移动 `=START` 和 `=END` 标记划定代理音频范围，为效果尾音留出空间。

5. 按 **⌘S**（**Ctrl+S**）保存。默认会渲染 `.RPP-PROX` 音频供父工程播放。子工程变长后，向外拉父工程对象边缘。

6. 右键点工程标签页，启用 `Defer rendering of subprojects (render on tab switch rather than save)` 后，切回父工程时才刷新代理。
