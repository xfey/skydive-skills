---
name: davinci-resolve-data-levels-tags
title: "视频与完整数据电平及色彩空间标签"
description: "区分源文件解读、监看范围、编码电平与色彩元数据，定位对比度偏差。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["数据电平", "视频", "完整", "伽马标签", "交付"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 220–223, 4050–4051"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=220"
---

# 视频与完整数据电平及色彩空间标签

10 位亮度标称视频范围为 **64–940**，完整范围为 **0–1023**。8 位对应 **16–235** 与 **0–255**。色度范围另计。

1. 在媒体池右键点击源文件 → `片段属性 > 视频 > 数据电平`。自动模式采用编码格式的常规约定，实际范围不同才手动指定。

2. 把视频当完整解读会抬黑压白，把完整当视频解读会扩大对比度，可能截断两端。用波形图对照已知黑白色块。

3. 按 **Shift+9** → `主设置 > 视频监看`，让外接输出电平匹配监视器输入。此设置独立于文件渲染。

![完整编码范围内的 10 位视频亮度标称范围](./assets/diagram.svg)

4. 按 **Shift+8** 到交付页，打开 `视频 > 高级设置 > 数据电平`。用自动或接收端指定范围，避免在调色节点重复压缩电平。

5. 支持的封装中，`色彩空间标签` 和 `伽马标签` 描述原色与传递函数，不会变换像素。回导后按相同电平设置对比波形。
