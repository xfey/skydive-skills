---
name: unity-canvas-scaling
title: "画布渲染模式与屏幕尺寸匹配"
description: "选择屏幕或世界空间渲染，预测参考像素在不同比例屏幕上的缩放。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "uGUI", "Canvas", "Canvas Scaler", "Match Width Or Height"]
sources:
  - title: "uGUI 2.0 · Canvas"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/class-Canvas.html"
  - title: "uGUI 2.0 · Canvas Scaler"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-CanvasScaler.html"
---

# 画布渲染模式与屏幕尺寸匹配

**GameObject → UI → Canvas → Inspector → Render Mode**

选择屏幕或世界空间渲染，预测参考像素在不同比例屏幕上的缩放。

- **Screen Space – Overlay** 无需摄像机，叠加到场景上方。根叠加画布应在层级根部。

- **Screen Space – Camera** 需指定 Render Camera。**Plane Distance** 决定 UI 平面相对裁剪面与附近几何体的位置。

- **World Space** 将矩形变换作为场景表面。按世界尺寸缩放，并指定 Event Camera 处理指针事件。

![Match 0 宽度 ×1.5 · Match 0.5 几何平均 ×1.225 · Match 1 高度 ×1](./assets/controls.svg)

- 屏幕模式选 **Canvas Scaler → UI Scale Mode → Scale With Screen Size**，在 **Reference Resolution** 输入设计尺寸。

- 选择 **Match Width Or Height**。Match 为 0 时倍率是屏宽除以参考宽，为 1 时取高度比，为 0.5 时取两者几何平均。

- 从 1600×900 到 2400×900，三档倍率分别为 1.5、约 1.225 与 1。用 Game 视图分辨率列表比较。
