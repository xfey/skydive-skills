---
name: davinci-resolve-split-slip-slide-trims
title: "用卷动、滑移和滑动修剪 J 切与 L 切"
description: "错开对白声画切点，调整反应镜头的内容和落点，同时保持场景总时长。"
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

# 用卷动、滑移和滑动修剪 J 切与 L 切

从 V1/A1 上两段相邻的同期声开始，切点两边都要有可延伸的源帧。下方保留环境底声。

1. 在 `剪辑` 页按 **Shift+Cmd+L**（Windows **Shift+Ctrl+L**）关闭 `链接选择`。按 **T**，将卷动指针放在 **音频** 接缝正中，确保两侧同时亮起。
2. 把 A1 切点向左卷动 **8 帧** 做 J 切，让下一句先在听者画面上响起。向右越过画面切点则形成 L 切，让上句延续到反应镜头。按 **/** 预览切点。

![固定画面切点，音频提前或延后](./assets/split.svg)

3. 若两个镜头间插有纯画面切出镜头，在修剪编辑模式拖动片段上部做 **滑移**。四画面检视器上排显示新的源入点与出点，时间线上两侧切点不动。
4. 拖动同一片段下方名称条做 **滑动**，将动作整体推后。源帧保持不变，前镜头变长、后镜头变短。按 **A** 并重新启用链接选择。

![滑移替换源帧，滑动移动两侧切点](./assets/trim.svg)
