---
name: fl-studio-newtime
title: "NewTime 变形标记与律动"
description: "固定周围瞬态，仅让指定事件靠近律动网格。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["NewTime", "变形标记", "律动"]
sources:
  - title: "Image-Line · NewTime"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Newtime.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# NewTime 变形标记与律动

1. 打开【播放列表 > 音频剪辑菜单 > 时间变形采样】，或将音频拖入混音器槽中的 NewTime。右键点击变形标记设置强拍，开启 Sync 与工程同步试听。

2. 按 **⇧** 点击插入变形标记，双击可添加或移除。在需校正瞬态的前后各设一个锚点。

3. 将中间标记拖到目标拍。一侧区间拉长，另一侧缩短。外侧锚点使其余乐句保持原位。

![检测位置 → 节拍不齐 · 变形 → 局部对齐 · 律动 → 交替偏移](./assets/diagram.svg)

4. 用【编辑 > 量化时间】对齐网格。加载律动模板后，距模板位置四分之一拍以内的标记转为黄色律动标记。转动 Groove 旋钮调整位移。

5. 用【作为音频剪辑发送到播放列表】输出变形后的音频。强拍对齐目标小节并将原剪辑静音，即可单独听校正结果。
