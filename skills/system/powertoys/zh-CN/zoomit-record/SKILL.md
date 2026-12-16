---
name: powertoys-zoomit-record
title: "用 ZoomIt 录制并修剪视频或 GIF"
description: "选择全屏、区域或窗口，并设置音频及摄像头输入。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["ZoomIt", "录制", "麦克风"]
sources:
  - title: "ZoomIt · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/zoomit"
  - title: "ZoomIt 快捷键 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/sysinternals/downloads/zoomit"
---

# 用 ZoomIt 录制并修剪视频或 GIF

选择全屏、区域或窗口，并设置音频及摄像头输入。

1. 进入 **PowerToys 设置 > ZoomIt > 录制**，有声视频选 MP4，动图选 GIF。缩放系数范围为 0.1–1.0。

2. 分别切换系统音频和麦克风输入。选择麦克风后可为其信号启用降噪或单声道混音。

3. **Ctrl+5** 录制全屏或放大画面。**Ctrl+Shift+5** 框选区域，可限制为 16∶9。**Ctrl+Alt+5** 录制指针下的窗口。

![全屏 — Ctrl + 5 → 区域 — Ctrl + Shift + 5 → 窗口 — Ctrl + Alt + 5](./assets/diagram.svg)

4. 在**录制**中指定摄像头叠层所在角落。录制时用 **Ctrl+C** 切换摄像头叠层。音源不可用时视频仍可能继续录制。

5. 按 **Ctrl+5** 停止。在修剪编辑器调整片段起止位置，或追加其他片段后保存。
