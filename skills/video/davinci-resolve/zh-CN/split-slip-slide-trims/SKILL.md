---
name: davinci-resolve-split-slip-slide-trims
title: "修剪编辑模式的卷动、滑移、滑动与声画分离剪辑"
description: "卷动音频切点形成 J 切或 L 切，用滑移改变源帧，用滑动联动修剪相邻片段。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [J 切, L 切, 卷动, 滑移, 滑动]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 剪辑师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Trimming"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 修剪编辑模式的卷动、滑移、滑动与声画分离剪辑

卷动改变一个公共切点，滑移同时改变源入点与出点，滑动同时移动两侧切点。三者均受素材余量限制，并保持总时长。

1. 按 **Shift+4** 到 `剪辑` 页，按 **Shift+Cmd+L**（Windows **Shift+Ctrl+L**）关闭 `链接选择`。按 **T**，将卷动指针放在 **音频** 接缝正中，确保两侧同时亮起。
2. 将 A1 切点卷到画面切点左侧形成 **J 切**，下一段声音提前进入。向右越过画面切点形成 **L 切**，上一段声音延续。按 **/** 预览。

![固定画面切点，音频提前或延后](./assets/split.svg)

3. 在修剪编辑模式拖动中间片段上部做 **滑移**。四画面检视器上排显示新的源入点与出点，时间线上两侧切点不动。
4. 拖动同一片段下方名称条做 **滑动**，将整个片段推后。源帧保持不变，前镜头变长、后镜头变短。按 **A** 并重新启用链接选择。

![滑移替换源帧，滑动移动两侧切点](./assets/trim.svg)
