---
name: fl-studio-export-tail
title: "渲染范围与余音模式"
description: "控制导出终点，选择让延迟和混响尾音延伸、截止或回绕。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["保留余音", "切除余音", "回绕余音"]
sources:
  - title: "Image-Line · Exporting Audio & MIDI"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_save_export.htm"
  - title: "Image-Line · File menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_file.htm"
---

# 渲染范围与余音模式

1. 在主窗口选择【文件 > 导出 > 波形文件】（**⌘R**，**Ctrl+R**）并命名。模式选择整首乐曲或当前样式。

2. 整首乐曲模式优先采用播放列表时间选区。清除选区可导出完整编排。末段剪辑之后的标记可延长渲染终点。

3. 【保留余音】在终点后继续渲染衰减。对于较长或延后出现的响应，可明确把时间线终点后移以包含安静间隔。

![保留余音 → 尾音延续 · 切除余音 → 固定长度 · 回绕余音 → 尾音混入开头](./assets/diagram.svg)

4. 【切除余音】在所选边界停止。若各文件必须等长，可指定相同的时间选区并选择此项。

5. 【回绕余音】将尾部效果混到开头以便循环。开头包含前一轮衰减，峰值可能升高。点击开始渲染。
