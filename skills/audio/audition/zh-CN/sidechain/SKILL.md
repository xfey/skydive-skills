---
name: audition-sidechain
title: "侧链发送与压缩器检测"
description: "用另一轨信号触发压缩器，同时保留两条可听输出路径。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["侧链", "动态处理", "发送", "闪避"]
sources:
  - title: "多轨会话中的路由和 EQ 控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
  - title: "向音频应用振幅和压缩效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/amplitude-compression-effects.html"
  - title: "在处理多轨会话时应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
  - title: "Adobe Audition CC Help and Tutorials (2015)"
    url: "https://helpx.adobe.com/archive/en/audition/cc/2015/audition_reference.pdf"
---

# 侧链发送与压缩器检测

检测器接收触发信号，增益衰减发生在插入压缩器的轨道上。

1. 选中需要降低的轨道。在`窗口 > 效果组 > 轨道效果`插入`振幅与压缩 > 动态处理`或支持侧链输入的压缩器。

2. 在效果窗口启用**侧链**，根据触发信号选择可用的单声道或立体声输入。使用动态处理时，将阈值以上设为压缩段。斜率为 1 的直通线不会产生避让。

![触发轨道 · 发送信号副本 · 侧链输入 · 检测器控制增益 · 目标轨道 · 衰减后的输出](./assets/diagram.svg)

3. 在触发轨道打开**混合器 > 发送**，启用发送，选择标有目标轨道和效果的侧链目的地。两轨输出仍接混音轨道。

4. 选**推子前**独立触发，选**推子后**跟随触发轨道的推子。提高发送量或降低阈值，直到**增益衰减表**随触发声变化。

5. 短起奏能抓住开头。延长释放可跨过音节间隙。切换发送电源能比较检测作用，同时保留触发轨道的主输出。
