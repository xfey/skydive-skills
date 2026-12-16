---
name: fl-studio-render-quality
title: "渲染质量、位深与抖动"
description: "设置工程采样率、离线插值和最终 16 位噪声整形。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["重采样", "抖动", "位深", "插件高质量模式"]
sources:
  - title: "Image-Line · Exporting Audio & MIDI"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_save_export.htm"
  - title: "Image-Line · Audio settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/envsettings_audio.htm"
---

# 渲染质量、位深与抖动

1. 先设置【选项 > 音频设置 > 采样率】，再打开【文件 > 导出 > 波形文件】（**⌘R**，**Ctrl+R**）。工程采样率决定 WAV 采样率。

2. 中间处理选 32 位浮点以保留余量，高分辨率 PCM 可选 24 位整数，交付要求时选 16 位整数。定点峰值应保持在满刻度内。

3. 在质量区选择重采样。Sinc 点数最高 512，提高点数可改善采样器和音频剪辑变调插值，但增加渲染时间。实时插值另行设置。

![插值 → Sinc 重采样 · 32 位浮点 → 继续处理 · 最终 16 位 → 仅抖动一次](./assets/diagram.svg)

4. 为所有插件启用高质量会调用支持此选项的插件高质量模式。第三方处理器若有独立离线设置，可查看各自的过采样选项。

5. 最终降为 16 位 WAV 时使用一次抖动，使量化误差与信号去相关。浮点中间文件或末级限制器已加抖动时关闭此项。
