---
name: audition-sample-conversion
title: "转换采样类型与抖动噪声修整"
description: "重采样、更改声道数量，并在最终降低至整数 PCM 位深时加入抖动。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["转换采样类型", "抖动", "噪声修整", "PCM"]
sources:
  - title: "使用采样类型 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/converting-sample-types.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
  - title: "在 Audition 中保存和导出音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
---

# 转换采样类型与抖动噪声修整

采样率决定可用带宽，位深决定单个采样的精度。两者可以独立设置。

1. 在波形中按 **⇧T**（Shift+T）或选`编辑 > 转换采样类型`。输入目标**采样率**。44.1 kHz 的奈奎斯特频率为 22.05 kHz。

2. 降采样时提高**高级 > 质量**，启用**前/后滤波器**抑制混叠。升采样无法恢复已缺失的高频。

![重采样 · 48 → 44.1 kHz · 位深度 · 32 位浮点 → 16 位 · 抖动 · 降低误差相关性](./assets/diagram.svg)

3. 选择**声道**。立体声转单声道取平均时，**左混合**和**右混合**各设 50%。反相成分可能抵消。

4. 中间处理保留 **32 位浮点**。按交付要求转为 **24 位**或 **16 位**整数 PCM。转整数前留出峰值余量。

5. 最终降低位深时加一次**抖动**。**抖动类型**可从**三角形**开始。**噪声修整**按频率重新分配噪声，采样率低于 32 kHz 时禁用。
