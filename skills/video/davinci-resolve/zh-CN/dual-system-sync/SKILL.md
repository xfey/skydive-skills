---
name: davinci-resolve-dual-system-sync
title: "自动同步音频与单声道映射"
description: "按波形或时间码同步，保留内嵌音频，再将外录声道映射为单声道。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [双系统录音, 波形同步, 声道映射, 单声道]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 剪辑师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Editors-Guide.pdf"
  - title: "Blackmagic Design · DaVinci Resolve 20 Editors Guide（英文版）"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Syncing Audio and Video"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 自动同步音频与单声道映射

**自动同步音频** 将外录声音链接到源片段。保留内嵌音频时，链接声道排在内嵌声道之后。

1. 按 **Shift+2** 到 `媒体` 页，右键点击 WAV → `片段属性 > 音频`，按源声道顺序确认所需的单声道输入。
2. 在媒体池多选视频和录音，右键选 `自动同步音频`。共用时钟选 `时间码`，录有共同声音选 `波形`。勾选保留内嵌音频与保留视频元数据。

![机内和外录波形按同一瞬态对齐](./assets/wav.svg)

3. 在列表视图查看 `同步的音频` 列。单条失败时只选该组重试，指定打板声清楚的声道编号。
4. 选中声道布局相同的已同步片段，打开 `检查器 > 文件 > 音频配置`。只启用所需的单声道。保留两个内嵌声道时，WAV 的第 **4** 路对应源片段第 **6** 路。
5. 需要立体声时，在 `片段属性 > 音频` 分别指定左右声道。同步声道与略有延迟的机内参考声叠加会产生梳状滤波。

![两路内嵌和四路链接音频中仅启用外录第四路](./assets/channels.svg)
