---
name: fl-studio-chopper
title: "快速切碎与切碎器乐谱"
description: "均匀细分长音，或套用已保存的节奏及重音。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["快速切碎", "切碎器", "绝对样式"]
sources:
  - title: "Image-Line · Piano roll Chopper Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_chp.htm"
  - title: "Image-Line · Piano roll Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_menu.htm"
---

# 快速切碎与切碎器乐谱

1. 在钢琴卷帘（**F7**）选中长音并设置吸附细分值。【工具 > 快速切碎】（**⌘U**，**Ctrl+U**）按此分辨率分割。

2. 需要不等分时打开【工具 > 切碎】（**⌥U**，**Alt+U**）。点击 Pattern 文件夹选取切碎器乐谱，在所选音高试听其节奏。

3. Time multiplier 左转可容纳更多重复，右转拉长模板。原音较短时乐句会被截短。

![原音 → 两个长音 · 快速切碎 → 等分 · 切碎器 → 模板节奏](./assets/diagram.svg)

4. 开启 Absolute pattern 按网格切分，关闭则在每个音符起点重新开始节奏。PAN 保持左侧可保留原声像，将 VEL 转向右侧可引入模板重音。

5. 开启 Group notes 将同一原音的片段编组。点击【接受】，选中组后按 **⌥G**（**Alt+G**）取消编组即可逐个修改。
