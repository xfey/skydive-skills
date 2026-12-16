---
name: fl-studio-newtone
title: "NewTone 音高校正、时序与 MIDI 传送"
description: "校正音高中心与漂移，调整过渡并把检测到的音符发送到乐器。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["NewTone", "音高校正", "音频转 MIDI"]
sources:
  - title: "Image-Line · NewTone"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Newtone.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# NewTone 音高校正、时序与 MIDI 传送

1. 在播放列表（**F5**）打开音频剪辑菜单 >【校正采样音高】，或在效果槽加载 NewTone 并拖入单声部录音。色块代表检测到的音符。

2. 提高 Center 使音块靠近最近的半音。Variation 控制音内漂移与颤音校正，Transition 控制音符之间的滑动。

3. 右键点击音符吸附音高，纵拖可重新定音。若单个音块含两个音高，先用切割模式分开再单独移动。

![检测 → 音高漂移 · 音高中心 → 校正音高 · MIDI → 离散音符](./assets/diagram.svg)

4. 拖动音块边缘调整时序。按 **⌘**（**Ctrl**）拖边缘可在条件允许时脱离相邻音符。在高级编辑中双击可调局部变化和过渡斜率。

5. 在通道机架（**F6**）选择接收乐器和样式。点击【发送至钢琴卷帘】获得 MIDI 音符。需要保留编辑后的人声音色时使用发送至播放列表。
