---
name: capcut-three-panel-split
title: "矩形蒙版与镜面蒙版分屏"
description: "固定分屏边界，在各分区内独立调节画面构图。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [三分屏, 镜面蒙版, 矩形蒙版, 多屏拼接, 画中画]
sources:
  - title: "How to Create a Split Screen Using Masks in CapCut PC · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=pzO7P5SW-Js"
  - title: "剪映电脑版－蒙版+层 制作多屏拼接播放的效果 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=18ac4TB_4cM"
  - title: "剪映电脑版入门 - 蒙版 矩形蒙版和镜面蒙版的基础用法 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=uO5Z1gOj5F0"
---

# 矩形蒙版与镜面蒙版分屏

**矩形** 限定四条边，**镜面** 保留两条平行线之间的区域。1920 × 1080 画布三等分时，分界线距左侧 **640、1280 像素**。

1. 将三段素材上下对齐首帧，居中素材放主轨并铺满画布，防止接缝露底。关闭重复原声。

2. 左侧上轨素材先用 `画面 > 基础 > 位置` 调整构图，再选 `画面 > 蒙版 > 矩形`，从上到下保留左边 640 像素。

![两条蒙版叠在全屏底片上组成三等分](./assets/comparison.svg)

3. 右侧素材选 **镜面**，旋转到两条边界竖直，再调整间距，只保留右边三分之一。两个蒙版的 **羽化** 都归零。

4. 若分屏内需要运镜，先右键 **新建复合片段**。外层加蒙版固定边界，双击进入内部给素材 **位置** 打关键帧。

![单画面与三等分拼接效果](./assets/before-after.png)
