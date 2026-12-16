---
name: davinci-resolve-dual-system-sync
title: "同步外录 WAV 并单独提取领夹麦"
description: "波形同步时保留机内参考声，再从链接的多通道录音中选出需要的单声道。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [双系统录音, 波形同步, 声道映射, 领夹麦]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 剪辑师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Editors-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Editors Guide（英文版）"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Syncing Audio and Video"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 同步外录 WAV 并单独提取领夹麦

剪访谈前先配置源片段。本例将机内立体声与四通道外录 WAV 配对。

1. 按 **Shift+2** 到 `媒体` 页，右键点击 WAV → `片段属性 > 音频`，记下源通道顺序，例如 **混音左、混音右、挑杆、领夹**。未命名的通道逐一试听。
2. 在 `媒体池` 多选对应视频和 WAV，右键选 `自动同步音频`。按波形同步，勾选保留内嵌音频和保留视频元数据。

![机内和外录波形按同一瞬态对齐](./assets/wav.svg)

3. 在列表视图查看 `同步的音频` 列。单条失败时只选该组重试，指定打板声清楚的声道编号。
4. 仅选声道布局相同的已同步视频。在 `检查器 > 文件 > 音频配置` 中取消机内立体声和链接声道 3–5，只保留第 **6** 声道，即录音机输入 **4**。
5. 在源片段检视器听爆破音。若声音发空或有重影，检查是否还同时启用了机内声或外录混音。

![两路内嵌和四路链接音频中仅启用一路领夹麦](./assets/channels.svg)
