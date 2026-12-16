---
name: audition-hardware-mapping
title: "音频硬件、缓冲延迟与声道映射"
description: "选择驱动和时钟，估算缓冲延迟并为各声道分配硬件端口。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["音频硬件", "CoreAudio", "ASIO", "音频声道映射"]
sources:
  - title: "如何在 Adobe Audition 中连接音频硬件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/workspace-and-setup/connecting-audio-hardware.html"
  - title: "多轨会话中的路由和 EQ 控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
  - title: "了解默认键盘快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 音频硬件、缓冲延迟与声道映射

硬件设置决定可用端口。多轨会话可以逐轨覆盖默认输入。

1. 打开 `Adobe Audition > 设置 > 音频硬件`（Windows `编辑 > 首选项 > 音频硬件`）。**设备类**在 Mac 上选 CoreAudio，在 Windows 上选 ASIO 或 MME。

2. 指定**默认输入**、**默认输出**和**采样率**。在**时钟**中选择为数字设备提供同步的端口。

![设备类 · CoreAudio · ASIO · I/O 缓冲区 · 128 ÷ 48 kHz ≈ 2.67 ms · 声道映射 · 左 → 1     右 → 2](./assets/diagram.svg)

3. CoreAudio 或 ASIO 的 **I/O 缓冲区大小**设为 128 个采样时，48 kHz 下每个缓冲约需 2.67 毫秒。往返监听还包括双向传输和驱动延迟。

4. 实时监听时减小缓冲，播放断续时增大。MME 用**延迟**控制。

5. 在**音频声道映射**中给左右声道指定接口输出。需要单个单声道端口时用轨道**输入**菜单。按住 **⌘⇧**（Ctrl+Shift）选择可同时分配给各轨。
