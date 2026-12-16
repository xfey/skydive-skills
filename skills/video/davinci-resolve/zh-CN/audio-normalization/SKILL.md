---
name: davinci-resolve-audio-normalization
title: "片段音量标准化与交付响度优化"
description: "保留片段相对音量或分别设定增益，选择交付时如何满足响度与峰值限制。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["音频电平标准化", "真峰值", "LUFS", "响度优化"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 969–970, 4055"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=969"
---

# 片段音量标准化与交付响度优化

片段标准化在混音前设定增益。交付标准化处理混音后的指定输出。峰值反映振幅，整体 LUFS 描述节目响度。

1. 按 **Shift+4** 到剪辑页，选中音频片段，右键 → `标准化音频电平`。采样峰值读取已有采样，真峰值估算采样间峰值，按听感对齐则选响度标准。

2. 在设置电平中选择相对（Relative），整组选段施加相同增益，保留音量关系。独立（Independent）为每段分别计算。

3. 峰值标准化时，**增益 = 目标值减实测峰值**。从 **−9** 到 **−3 dBFS** 将整段连同底噪提高 **6 dB**。

![片段共用增益、逐段独立增益与最终输出标准化](./assets/diagram.svg)

4. 按 **Shift+8** 到交付页，打开 `音频 > 音频标准化`。选择输出轨道和标准。按标准进行标准化时，响度或峰值先达到限制即停止提升。

5. 按标准优化（Optimize to Standard）在限制峰值的同时使响度落入目标区间。已完成母带处理且要求保持原动态的总线关闭标准化。
