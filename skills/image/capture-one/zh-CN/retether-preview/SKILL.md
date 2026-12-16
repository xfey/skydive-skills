---
name: capture-one-retether-preview
title: "ReTether 补传与新照片预览时机"
description: "ReTether 管理重新连接后的补传，自动选择决定何时在查看器切换新照片。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["断线补传", "自动选择新拍摄", "自动暂停", "ReTether", "Auto Select New Capture", "Auto Pause"]
sources:
  - title: "ReTether"
    url: "https://support.captureone.com/hc/en-us/articles/14075830227229-ReTether"
  - title: "Selecting the appropriate capture preview"
    url: "https://support.captureone.com/hc/en-us/articles/360002556797-Selecting-the-appropriate-capture-preview"
---

# ReTether 补传与新照片预览时机

ReTether 管理重新连接后的补传，自动选择决定何时在查看器切换新照片。

1. USB 流程（16.3 起）适用于受支持的佳能或尼康机型。在**设置 > 拍摄**启用 **ReTether**，插卡并先建立联机连接。

2. 断开后可在两小时内拍到卡上。重新连接会补传这段时间的照片，套用下一个拍摄命名与调整项。补传时继续拍摄可能改变计数顺序。

![已连接 (USB) · 断开连接 (存储卡 · 最长两小时) · 重新连接 (导入断开期间的照片)](./assets/controls.svg)

3. 在**相机 > 自动选择新拍摄**选**从不**固定选区，或选**立即**优先显示。**自动暂停**允许检查照片时暂缓切换，拍摄仍继续。

4. **完全就绪时**（旧版为**就绪时**）等待调整完成。**预览就绪时**（16.8 起）先显示预览，在后台完成耗时的 AI 调整。
