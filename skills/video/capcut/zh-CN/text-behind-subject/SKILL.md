---
name: capcut-text-behind-subject
title: "智能抠像与文字前后遮挡"
description: "将文字置于原片和同步前景抠像之间，在复合片段内独立控制文字动画。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [主体遮挡文字, 智能抠像, 复合片段, 文字穿插, 关键帧]
sources:
  - title: "剪映专业版 · 电脑端功能介绍"
    url: "https://www.capcut.cn/"
  - title: "文字在人物背后效果，只需3步 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1S24y1F7Ej/"
  - title: "How To Add Text Behind Object In CapCut PC · CapCut PC"
    url: "https://www.youtube.com/watch?v=KTilsaiMook"
  - title: "How to Put Text Behind a Person in CapCut 2026: The Viral Depth Effect"
    url: "https://www.capcut.com/resource/how-to-put-text-behind-a-person-in-capcut"
---

# 智能抠像与文字前后遮挡

上层抠像只遮住文字与主体重合的部分。两层视频要对齐源帧、裁剪范围和位置大小。

1. 选中裁好时长的原片，按住 **Option**（Windows **Alt**）向上拖动复制，首帧吸附对齐。上轨静音，中间给文字留一轨。
2. 点 `文本 > 新建文本`，将标题放在跨越前景轮廓的位置。只框选文字和下层视频，右键 **新建复合片段**。上轨副本留在复合片段外。

![下方复合片段内含文字和原片，上方单独保留前景主体](./assets/stack.svg)

3. 选上轨副本，打开 `画面 > 抠像 > 智能抠像`。主体移动时若出现重影，核对两份素材的起点、裁剪和缩放。
4. 双击进入复合片段，在文字 **位置** 上打两个关键帧，例如相隔 **12 帧**，改变 X 值让文字横向经过遮挡区。返回主时间线预览合成。

![只移动复合片段里的文字，原片和抠像层不动](./assets/travel.svg)

![文字置顶与前景抠像遮挡文字的对比](./assets/before-after.png)
