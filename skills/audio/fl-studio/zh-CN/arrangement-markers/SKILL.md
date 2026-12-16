---
name: fl-studio-arrangement-markers
title: "编排克隆与时间标记"
description: "比较不同编排，跳过指定区域，将拍号变化限定到选区。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["编排", "时间标记", "拍号"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
  - title: "Image-Line · Keyboard & Mouse Shortcuts"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_shortcuts.htm"
---

# 编排克隆与时间标记

1. 打开【播放列表（**F5**） > 编排选择器 > 克隆】复制布局。用同一选择器切换编排。不同编排可以引用同一工程的样式和音频通道。

2. 在克隆编排中可独立移动或删除剪辑。只为其中一个编排修改共用乐谱前，先选【剪辑菜单 > 设为唯一】。

3. 选择【时间标记 > 添加标记】（**⌥T**，**Alt+T**），命名后沿标尺拖动。右键点击标记指定播放动作。

![克隆 → 共用来源 · 标记跳过 → 跳到下一标记 · 拍号 → 4/4 → 3/4 → 4/4](./assets/diagram.svg)

4. 【循环】在乐曲结束时返回这里，【标记循环】在下一标记处返回这里，【标记跳过】向前跳到下一标记并保留区间内剪辑。

5. 在标尺选定范围后执行【添加拍号变化】（**⇧⌥T**，**Alt+Shift+T**）。选区终点处会添加第二个标记恢复之前的拍号。
