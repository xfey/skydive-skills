---
name: fl-studio-patcher-bands
title: "Patcher 内的 Frequency Splitter 分频"
description: "开放独立频段输出，设置分频点，合并频段并避免重复主输出。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Patcher", "Frequency Splitter", "分频"]
sources:
  - title: "Image-Line · Patcher"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Patcher.htm"
  - title: "Image-Line · Frequency Splitter"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Frequency%20Splitter.htm"
---

# Patcher 内的 Frequency Splitter 分频

1. 打开【混音器 > 效果槽 > Patcher > Map】。添加 Frequency Splitter，将 From FL Studio 黄色输出连接到其输入。

2. Bands 选 2 时使用一个低频分频点，选 3 时分别设置低、高分频点。移动频率控件可确定中频范围。

3. 右键点击分频模块 >【输出 > 音频】，启用需要的附加输出。在 Sends 中为低、中、高频分别指定与启用端口对应的目标。

![低频 → 低于分频点 · 中频 → 两个分频点之间 · 高频 → 高于分频点](./assets/diagram.svg)

4. 各频段连接各自的处理器，再汇到 To FL Studio。移除并行主输出及干声直通线。右键点击各发送开关可独奏辨认频段。

5. 最小相位分频无额外延迟，线性相位以延迟换取相位对齐。比较处理前后的频段时保持分频设置相同。
