---
name: fl-studio-split-mixer
title: "拆分混音器轨道与裁除补偿静音"
description: "分轨导出对齐的 WAV，区分总线、主轨处理与延迟补偿填充。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["拆分混音器轨道", "分轨", "裁除 PDC 静音"]
sources:
  - title: "Image-Line · Exporting Audio & MIDI"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_save_export.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# 拆分混音器轨道与裁除补偿静音

1. 在主窗口选择【文件 > 导出 > 波形文件】（**⌘R**，**Ctrl+R**）。选择整首乐曲、统一的时间范围和 WAV，启用拆分混音器轨道。

2. 每条活跃混音器轨道单独成文件。在混音器（**F9**）取消目标静音并给多输出乐器的目标轨命名。按播放列表行导出可用【播放列表 > 工具 > 导出所有播放列表轨道】。

3. 启用插入效果会写入插入处理。独立分轨绕过主轨效果。需要处理后的立体声参考时，可关闭拆分并开启主轨效果单独导出。

![插入轨 A / B → 分别输出 WAV · 总线 → 已汇总信号 · 裁除补偿静音 → 共用起点](./assets/diagram.svg)

4. 开启裁除 PDC 静音可去掉 WAV 开头的补偿填充。关闭则以静音保留延迟。该开关改变文件起点，自动延迟补偿仍然有效。

5. 选择切除余音可保持长度一致。重建时使用已渲染总线或它的各路输入，若同时叠加会重复播放这些内容。
