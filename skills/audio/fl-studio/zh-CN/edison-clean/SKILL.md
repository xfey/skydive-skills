---
name: fl-studio-edison-clean
title: "Edison 噪声采样、修剪与归一化"
description: "学习底噪，监听被消除的声音，在峰值归一化前修剪安静边缘。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Edison", "降噪", "修剪边缘噪声", "归一化"]
sources:
  - title: "Image-Line · Edison - Menu buttons"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_3.htm"
  - title: "Image-Line · Audio Editor - Noise Removal Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/editortool_clean.htm"
  - title: "Image-Line · Edison - Special controls"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_5.htm"
---

# Edison 噪声采样、修剪与归一化

1. 在 Edison 选取只有稳定底噪的一小段。执行【工具 > 获取噪声特征】（**⌥U**，**Alt+U**）。

2. 重新选取要清理的音频，打开【工具 > 清理（降噪）】（**⌘U**，**Ctrl+U**）。启用降噪并预听。Amount 按分贝设置抑制量。

3. 开启 Output noise only 监听将被移除的声音。若听到音高细节或辅音，可减小抑制量。应用前关闭该监听。

![噪声样本 → 仅底噪 · 修剪边缘噪声 → 保留中间声音 · 归一化 → 峰值达 0 dBFS](./assets/diagram.svg)

4. 纵拖峰值表设置门限。【工具 > 修剪边缘噪声】移除安静首尾。阈值过高可能截短轻柔起音与衰减。

5. 选中目标范围并选择归一化（**⌘N**，**Ctrl+N**），将最高峰值提升到满刻度。残留噪声也会得到相同增益。
