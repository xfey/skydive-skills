---
name: fl-studio-pattern-song
title: "样式与乐曲播放模式"
description: "切换播放范围，查找空样式，区分样式音符和通道的共用设置。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["样式模式", "乐曲模式", "克隆"]
sources:
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
  - title: "Image-Line · Patterns menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_patterns.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# 样式与乐曲播放模式

1. 点击播放键旁的 PAT / SONG 或按 **L**。样式模式循环工具栏当前样式，乐曲模式跟随播放列表的播放头与时间选区。

2. 按 **F6** 打开通道机架。切换样式时，各行步进、钢琴卷帘乐谱以及关联事件一同切换。

3. 选择【样式 > 查找下一个空样式】（**F4**）并命名。原有乐器与混音器分配仍然可用。

![样式 → 循环当前乐谱 · 乐曲 → 沿时间线播放 · 克隆 → 独立编辑音符](./assets/diagram.svg)

4. 按 **F5** 打开播放列表，在选取器面板选好样式，用绘制工具（**P**）点击放置。多次放置的剪辑引用同一样式。

5. 选择【样式 > 克隆】（**⇧⌘C**，Windows **Ctrl+Shift+C**）修改副本乐谱。两份样式仍共用音源预设。

6. 若字母键触发音符，按 **⌘T**（**Ctrl+T**）关闭【将打字键盘用作钢琴键盘】。空格键开始或停止播放。若系统未占用快捷键，**⌘空格**（**Ctrl+空格**）可暂停。
