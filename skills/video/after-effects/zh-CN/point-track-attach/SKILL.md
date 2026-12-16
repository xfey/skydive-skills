---
name: after-effects-point-track-attach
title: "点跟踪：特征区域、附加点与运动目标"
description: "设置单点或双点跟踪，将位移、旋转或缩放数据应用到目标图层。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["跟踪运动", "点跟踪", "附加点", "空对象"]
sources:
  - title: "After Effects 中的跟踪和稳定运动工作流程"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
  - title: "星美男 AE 公开课 • 45 单点跟踪"
    url: "https://www.lookae.com/xmn-ae/"
---

# 点跟踪：特征区域、附加点与运动目标

单点用于计算位移。双点连线的角度与长度变化用于计算旋转和缩放。

1. 选中素材，打开 `窗口 > 跟踪器`，点 **跟踪运动**。跟踪类型选 **变换**。勾选 **位置**，按需增加 **旋转** 或 **缩放**。

2. 在 **图层** 面板把内框紧贴清晰的角点。外框只需容纳相邻两帧间最大的位移。

![跟踪器区域、特征、搜索、附加点](./assets/diagram.svg)

3. 拖动 **附加点** 十字可单独调整目标偏移，不改变特征区域。双点跟踪时，在同一刚性平面上拉开两点距离，减少角度抖动。

4. 点 **向前分析**。首次滑脱时退回最后准确帧，调整搜索框，先 **向前分析 1 个帧** 再继续。

5. 点 **编辑目标** 指定目标层，再点 **应用**。选择 **X 和 Y** 或单轴。要带动多个图层，可应用到空对象，再将各层的父级指向它。
