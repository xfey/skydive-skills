---
name: audition-speech-alignment
title: "自动语音对齐与 ADR 同步"
description: "将补录对白对齐参考录音，区分整体偏移与音节间距变化。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["自动语音对齐", "ADR", "参考剪辑"]
sources:
  - title: "了解如何编辑和排列剪辑 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/arranging-editing-multitrack-clips.html"
  - title: "在 Adobe Audition 中导入和使用视频剪辑 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/video-and-surround-sound/importing-video-video-clips.html"
  - title: "Adobe Audition CC Help and Tutorials (2015)"
    url: "https://helpx.adobe.com/archive/en/audition/cc/2015/audition_reference.pdf"
---

# 自动语音对齐与 ADR 同步

自动对齐比较同一段台词两次录音的节奏。需要能清楚区分的参考录音与替换录音。

1. 在多轨中把参考录音与补录分别放在两条音轨上。修剪至相同语句，让两个剪辑在目标起点附近重叠。

2. 若偏移恒定，移动整段即可。若音节逐渐错开，先选参考剪辑，再按住 **⌘**（Ctrl）单击补录剪辑，选`剪辑 > 自动语音对齐`。

![参考剪辑 · 原始时序 · ADR 剪辑 · 各处偏移不同 · 对齐后 · 起音匹配](./assets/diagram.svg)

3. 将同期声设为**参考剪辑**，将补录设为待对齐剪辑。对话框提供声道选择时，用语音最清楚的一路比较。

4. 执行对齐，在`窗口 > 视频`中对照画面播放对齐结果。单听补录时将参考轨静音。

5. 若多出的字词使后半段错位，在相同停顿处拆分两条剪辑，分段配对对齐。保留参考剪辑原有的会话位置。
