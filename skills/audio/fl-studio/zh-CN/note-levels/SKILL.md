---
name: fl-studio-note-levels
title: "音符控制栏与随机力度人性化"
description: "逐音编辑力度、声像和微调音高，在保留旋律的同时加入细微变化。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["随机化", "人性化", "力度", "微调音高"]
sources:
  - title: "Image-Line · Piano roll"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll.htm"
  - title: "Image-Line · Piano Roll Randomize Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_random.htm"
  - title: "Image-Line · Piano roll Scale Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_scale.htm"
---

# 音符控制栏与随机力度人性化

1. 在钢琴卷帘（**F7**）上拉下方分隔线，打开左侧控制选择器，选择【音符力度】、【音符声像】或【音符微调音高】。柱条对齐起音。

2. 拖动柱条前先选中一个声部，以便在重叠音符中单独编辑。双击音符查看属性，声像与音高中点为原值。

3. 使用【工具 > 缩放电平】（**⌥X**，**Alt+X**）给选区数值乘以倍率或增加偏移。降低倍率可压缩变化幅度。

![力度 → 重音轮廓 · 人性化 → 细微变化 · 声像 → 中点为中央](./assets/diagram.svg)

4. 要增加人性化变化，打开【工具 > 随机化】（**⌥R**，**Alt+R**）。关闭 Pattern，开启 Levels，略增 VEL。关闭处理前重置以保留重音。

5. 启用 Bipolar 让数值围绕原值上下浮动。切换 Levels 随机种子试听后接受。部分插件会忽略逐音声像或微调音高。
