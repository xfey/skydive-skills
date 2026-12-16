---
name: fl-studio-edison-convolution
title: "Edison 模糊与卷积混响"
description: "沿时间扩散瞬态，或把脉冲响应应用到选中的波形。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Edison", "模糊", "卷积混响"]
sources:
  - title: "Image-Line · Edison - Menu buttons"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_3.htm"
  - title: "Image-Line · Audio Editor - Blur Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/editortool_blur.htm"
  - title: "Image-Line · Audio Editor - Convolution Reverb"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/editortool_reverb.htm"
---

# Edison 模糊与卷积混响

1. 在 Edison 拖选波形，打开【工具 > 模糊】（**⌘B**，**Ctrl+B**）。预听时对选中声音应用卷积窗。

2. 增大 Amount 扩宽时间窗并柔化短峰值。Mix 在原始起音和扩散后的声音之间混合。

3. 要让相邻音频也参与边界处理，开启 Use data outside selection。关闭则只用选区内素材作为输入。

![瞬态 → 短起音 · 模糊 → 扩宽时间窗 · 脉冲响应 → 衰减尾音](./assets/diagram.svg)

4. 要使用指定响应，保持 Edison 焦点，打开【工具 > 卷积混响】（**⌘R**，**Ctrl+R**）。在 Impulse 面板载入脉冲，独立调整 Dry 与 Wet。

5. 预听选区末端，留意衰减是否截断。需要时把更多尾部静音纳入选区。点击接受会将结果写入 Edison 波形缓存。
