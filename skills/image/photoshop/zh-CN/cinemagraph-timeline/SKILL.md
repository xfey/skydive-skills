---
name: photoshop-cinemagraph-timeline
title: "局部动态图的时间轴关键帧、静帧蒙版与循环衔接"
description: "错开两条视频轨并交叉淡化，用静帧蒙版限定运动范围，按工作区域渲染循环。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [局部动态, 视频时间轴, 关键帧, 循环]
sources:
  - title: "在 Photoshop 中创建时间线动画 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/add-video-and-animation/use-keyframes/create-timeline-animation-workflow.html"
  - title: "在 Photoshop 中为图层属性制作动画 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/add-video-and-animation/use-keyframes/overview-of-animating-layer-properties.html"
  - title: "在 Photoshop 中导出视频文件和图像序列 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/save-and-export/export-files-to-different-formats/export-video-files-or-image-sequences.html"
  - title: "Make a Cinemagraph from a video in Photoshop, & animated gif tutorial - PhotoshopCAFE"
    url: "https://photoshopcafe.com/tutorials/make-a-cinemagraph-from-a-video-in-photoshop-animated-gif-tutorial/"
---

# 局部动态图的时间轴关键帧、静帧蒙版与循环衔接

固定机位素材时长为 **T**，预留小于素材一半的重叠时长 **d**，循环长度为 **T − d**。图示用 **5 秒** 素材和 **1 秒** 重叠。

1. 打开视频和 `窗口 > 时间轴`。按 **Cmd+J**（Windows **Ctrl+J**）复制视频层，在 **图层** 面板把副本拖出视频组，放在原轨上方单独一轨。
2. 从下轨裁去开头 **d** 秒，再把剩余片段移到时间轴起点。上轨只保留开头 **d** 秒，两轨右端对齐。
3. 展开上轨。首帧设 **不透明度 0%** 并点秒表，移到末帧设 **100%**。Photoshop 自动添加第二个关键帧，并在两点间插值。

![四秒循环，素材 1–5 秒，淡入素材 0–1 秒，显示动态区域](./assets/diagram.svg)

4. 回到起点，选顶层，按 **Shift+Option+Cmd+E**（Windows **Shift+Alt+Ctrl+E**）盖印可见图层。把静帧放在两轨上方，覆盖整个循环。加白蒙版，只在需要运动的区域刷黑。
5. 把工作区域设为合成时长，排除重复末帧。选 `文件 > 导出 > 渲染视频`，设 **范围 > 工作区域**。是否循环播放由播放器控制。

![时间轴轨道，蒙版静帧，上轨视频，下轨视频](./assets/settings.svg)
