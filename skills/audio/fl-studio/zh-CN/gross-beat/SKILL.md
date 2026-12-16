---
name: fl-studio-gross-beat
title: "Gross Beat 时间槽与音量门控"
description: "读取时间缓冲，平滑阶梯门控，并自动切换同步槽位。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Gross Beat", "时间槽", "音量门控"]
sources:
  - title: "Image-Line · Gross Beat"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Gross%20Beat.htm"
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
---

# Gross Beat 时间槽与音量门控

1. 在混音器（**F9**）加载 Gross Beat。分别选择绿色时间槽和橙色音量槽，每个库有 36 个可编辑包络。

2. 时间图横向为四拍，纵向为八拍历史音频。水平段按正常速度播放，垂直下跳回到缓冲区更早的位置。

3. 右键点击添加包络点。音量侧用保持线段在满电平与零之间交替产生门控。稍增 ATT 和 REL 可减轻咔嗒声。

![时间映射 → 重复偏移 · 音量门控 → 开启与关闭 · 槽位控制 → 保持线段](./assets/diagram.svg)

4. 右键点击槽位区 >【创建自动控制剪辑】。把目标槽位值复制到播放列表节点，为进入该点的过渡选择保持，避免经过中间槽位。

5. Trig Sync 控制切换请求在拍或小节的何时生效，Pos Sync 控制从包络的什么位置进入。用内部 Time 混合量调整效果强度。
