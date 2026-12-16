---
name: audition-punch-roll
title: "穿插并滚动录制、预卷与替换录音"
description: "设置带预卷的固定录音切入点，或把替换录音限制在指定区间。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["穿插与滚动", "预卷", "再次插入"]
sources:
  - title: "使用 Adobe Audition 录制和编辑音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/importing-recording-and-playing/recording-audio.html"
  - title: "使用可视键盘快捷键和自定义快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/workspace-and-setup/finding-customizing-shortcuts.html"
  - title: "在 Adobe Audition 中导入和使用视频剪辑 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/video-and-surround-sound/importing-video-video-clips.html"
---

# 穿插并滚动录制、预卷与替换录音

穿插与滚动在切入点前预先播放。选区穿插还固定了录音终点。

1. 多轨中选轨道**输入**，点**预备录音**并设置监听。右键**录音**选择**穿插与滚动模式**，或按 **⌥⇧空格**（Alt+Shift+空格）。

2. 在 Audition 设置（Windows 首选项）的**播放与录音**中设**预卷**。默认五秒。

![预卷 · 回放 · 5 秒 · 穿插点 · 开始录音 · 多次录音 · 相同起点](./assets/diagram.svg)

3. 播放头放在切入点，点**录音**。先回放前一段，到点开始录制。视频面板可叠加倒计时。

4. 在`编辑 > 键盘快捷键`中给**再次插入**分配按键，可停止当前回放或录音，从上次穿插点带预卷重录。

5. 限定替换范围时切回常规录音，在预备轨道选时间区间，从区间前开始录音。区间结束后恢复回放，多次录音叠放在同一轨道。
