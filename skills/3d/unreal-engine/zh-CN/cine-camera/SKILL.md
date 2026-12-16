---
name: unreal-engine-cine-camera
title: "胶片背板、焦距与跟踪对焦"
description: "明确传感器尺寸，匹配镜头构图与对焦距离。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["影视", "Cine Camera Actor", "Filmback", "Tracking Focus"]
sources:
  - title: "Epic Games · 虚幻引擎中的过场动画摄像机"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-cameras-in-unreal-engine?application_version=5.5"
---

# 胶片背板、焦距与跟踪对焦

**过场动画摄像机Actor → 细节 → 摄像机组件 → 胶片背板**

明确传感器尺寸，匹配镜头构图与对焦距离。

- 选择预设或输入**传感器宽度与高度**，单位毫米。宽除以高得到传感器宽高比。

- 传感器宽度固定时，增加**当前焦距**会收窄水平视野。水平视场角 = 2 × atan(宽度 ÷ (2 × 焦距))。

- 降低**当前光圈**的f值可减小景深。镜头设置限制可用范围，物理曝光也会随光圈变化。

![传感器 / 构图 · 距离 / 焦平面 · 光圈值 / 景深](./assets/controls.svg)

- **对焦设置 → 手动**可输入厘米距离或使用吸管。**跟踪**按相对偏移跟随要跟踪的Actor。

- 开启**绘制调试焦点平面**显示焦平面。对焦偏移移动平面，平滑对焦变化引入由插值速度控制的滞后。
