---
name: unreal-engine-viewport-buffers
title: "分离几何体、光照与GBuffer通道"
description: "在同一视角下逐项排除输入，定位着色问题。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "View Mode", "Lighting Only", "Buffer Visualization"]
sources:
  - title: "Epic Games · 虚幻引擎视图模式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/viewport-modes-in-unreal-engine?application_version=5.6"
---

# 分离几何体、光照与GBuffer通道

**视口 → 有光照（视图模式）→ 缓冲区可视化**

在同一视角下逐项排除输入，定位着色问题。

- **⌥4（Alt+4）**返回有光照，**⌥3（Alt+3）**切到无光照，查看去掉场景光照后的表面颜色。

- **⌥2（Alt+2）**显示线框。要查看Nanite实际绘制的三角形，选 Nanite可视化 → 三角形。

- **⌥6（Alt+6）**选择仅光照，用中性材质观察明暗。**⌥5（Alt+5）**选择细节照明，保留法线贴图细节。

![线框 / 边线 · 仅光照 / 中性材质 · GBuffer / 分通道](./assets/controls.svg)

- 延迟渲染下打开**缓冲区可视化 → 概览**。对照基础颜色、粗糙度和金属感，识别打包通道接错的问题。

- 选择**世界法线**查看朝向突变。控制台输入 `viewmode lit` 恢复正常着色。
