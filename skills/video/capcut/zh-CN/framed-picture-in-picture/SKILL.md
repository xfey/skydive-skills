---
name: capcut-framed-picture-in-picture
title: "画中画边框与投影"
description: "用矩形蒙版和不透明度分别控制画中画边框宽度、投影偏移和虚实。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [画中画, 白边, 投影, 矩形蒙版, 复合片段]
sources:
  - title: "CapCut PC Drop Shadow Tutorial (Works on Videos, Images, Stickers & Cutouts!) · Ted's Tricks"
    url: "https://www.youtube.com/watch?v=L0jFI-hwuq8"
  - title: "3天学会视频剪辑（二）关键帧/蒙版/画中画/跟踪/抠像功能 全方位实操讲解#剪辑教程 · 大头圆圆 "
    url: "https://www.youtube.com/watch?v=E7uhnixtftA"
  - title: "How to Create a Shadow Frame Effect on CapCut PC (2024) | Step-By-Step Guide · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=tYp-ehE_skQ"
---

# 画中画边框与投影

画中画下垫一层做边框，再下一层偏移做阴影。将三层合成复合片段可保持相对位置不变。

1. 将小窗素材放到背景上轨，在 `画面 > 基础 > 位置大小` 调整 **缩放、位置**。可先将小窗宽度设为画布的四分之一。

2. 中间插入白色纯色素材，选 `画面 > 蒙版 > 矩形`，羽化归零。拖四边，在 1080p 画布上各露约 **4 像素** 白边。

![投影、边框与画中画素材的叠放顺序](./assets/comparison.svg)

3. 白底下再放黑色素材，蒙版大小对齐白框外沿。蒙版向右、向下各偏约 **8 像素**，稍加羽化，`混合 > 不透明度` 设 **35%**。

4. 将小窗、边框和投影裁成等长，只选这三层右键 **新建复合片段**。给外层 **位置** 打关键帧即可整体移动。

![小窗添加边框和投影前后](./assets/before-after.png)
