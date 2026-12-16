---
name: premiere-pro-multiband-compressor
title: "多频段压缩器：分频、压缩比与时间参数"
description: "将音频分成四个频段，在输出增益与限幅前独立处理各频段动态。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["多频段压缩器", "分频", "阈值", "起奏", "释放"]
sources:
  - title: "在 Premiere 中应用音频效果"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/audio-effects-library.html"
  - title: "使用“音轨混音器”应用效果"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/apply-effects-using-audio-track-mixer.html"
---

# 多频段压缩器：分频、压缩比与时间参数

三个分频点划分四个频段，每段可独立设置压缩、增益、独奏与旁路。

1. 按 **Shift+6** 打开**音轨混合器**，展开**显示/隐藏效果和发送**，在效果槽选**振幅和压缩 > 多频段压缩器**，双击效果名。

2. 拖动**分频**标记或输入低、中、高分频频率。**独奏**单听该段，**旁路**让该段未经处理通过。

3. **阈值**范围为 −60 至 0 dB，**压缩比**为 1:1 至 30:1。设 3:1 时，稳态输入高于阈值 6 dB，补偿前输出高于阈值 2 dB。

![四段分频与三比一压缩](./assets/controls.svg)

4. **起奏**（0–500 毫秒）控制压缩介入速度，**释放**（0–5000 毫秒）控制恢复时间。短起奏压制瞬态，释放过短可能产生抽吸感。

5. 分段**增益**调频谱平衡，**输出增益**调整合并电平。可选**限幅器**位于输出增益后，用**裕度**设最终上限。
