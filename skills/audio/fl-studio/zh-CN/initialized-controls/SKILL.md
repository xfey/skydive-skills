---
name: fl-studio-initialized-controls
title: "初始化控件与播放时复位"
description: "查找保存的乐曲起始值，清除删除剪辑后仍然存在的复位事件。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["初始化控件", "初始化乐曲", "删除事件"]
sources:
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
  - title: "Image-Line · The Browser"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/browser.htm"
---

# 初始化控件与播放时复位

1. 打开【浏览器 > 当前工程 > 初始化控件】。采用样式分层的布局时展开【当前工程 > 样式 > 初始化控件】。各项记录乐曲起始值。

2. 创建自动控制剪辑时可能单独保存旋钮当前位置。删除剪辑或解除链接后，播放开始时该初始化仍可能生效。

3. 找到对应插件和参数，右键点击条目选择【删除事件】。此操作仅清除该初值，保留其他控件的初始化。

![已存初值 → 乐曲初始化 · 自动控制 → 后续变化 · 重新播放 → 返回初值](./assets/diagram.svg)

4. 需要固定起始值时，调整旋钮并右键选择【以此位置初始化乐曲】。重新播放时将采用新值。

5. 若在播放中途发生变化，可检查当前样式中该参数的【编辑事件】和已链接的自动控制剪辑。两者都可在初始化后接管参数。
