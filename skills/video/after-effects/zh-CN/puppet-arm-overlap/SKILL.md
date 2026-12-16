---
name: after-effects-puppet-arm-overlap
title: "人偶工具：网格、变形与重叠控点"
description: "调节网格密度，约束局部变形，用重叠控点指定相交区域的前后关系。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["人偶位置控点", "重叠控点", "网格", "角色动画"]
sources:
  - title: "在 After Effects 中使用人偶工具制作动画"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/animate-in-after-effects/animate-with-puppet-tools/animating-puppet-tools.html"
  - title: "星美男 AE 公开课 • 66 木偶工具"
    url: "https://www.lookae.com/xmn-ae/"
---

# 人偶工具：网格、变形与重叠控点

人偶根据图层轮廓建立三角网格。位置控点约束位置，弯曲控点调整局部旋转和缩放，重叠控点控制网格内的前后关系。

1. 矢量层可按 **Shift+Cmd+C**（Windows **Shift+Ctrl+C**）预合成，将所有属性移入。关闭 **折叠变换**，在轮廓外留出透明空间供变形。

2. 在参考帧选 **人偶位置控点工具**，在同一连通区域内单击，分别放置固定点和运动点。打开 **显示网格** 查看三角形分布。

![人偶网格、位置控点、网格变形、重叠优先级](./assets/diagram.svg)

3. 调整 **扩展** 覆盖轮廓边缘，避免跨过需要保留的空隙。使用 **高级** 引擎时可调高 **密度** 细化弯曲。先确定网格结构，再做动画。

4. 移动时间指示器，拖动位置控点生成变形关键帧，按 **U** 调节时序。要同时控制一个点的位置、缩放和旋转，可选 **人偶高级控点工具**。

5. 用 **人偶重叠控点工具** 在未变形的轮廓上布点。**置前** 为正值时该区域位于未设置控点的区域之前，负值则靠后。**范围** 控制影响半径。
