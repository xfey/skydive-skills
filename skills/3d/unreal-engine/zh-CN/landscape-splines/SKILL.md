---
name: unreal-engine-landscape-splines
title: "地形样条与连续道路网格体"
description: "让地形与重复网格段跟随可编辑样条控制点。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["地形", "Landscape Splines", "Reserve for Splines", "Spline Meshes"]
sources:
  - title: "Epic Games · 虚幻引擎地形样条线"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/landscape-splines-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎地形编辑层"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/landscape-edit-layers-in-unreal-engine?application_version=5.6"
---

# 地形样条与连续道路网格体

**地形 → 管理 → 样条线 · ⇧2（Shift+2）**

让地形与重复网格段跟随可编辑样条控制点。

- 在分层地形中新建空编辑层，右键 → **为样条保留**。保留已有内容的层会清除其原有编辑。

- 用 **⌘+单击（Ctrl+单击）**创建控制点，保持修饰键再次单击连接线段。拖动控制点改变高程，旋转调整切线方向。

- **宽度**设定半宽，**侧面衰减**控制边缘过渡。按挖填需求切换抬高地形与降低地形。

![控制点 / 切线 · 宽度 / 衰减 · 线段 / 网格体](./assets/controls.svg)

- 选择线段 → **样条网格体 → +**。指定网格体，使前向轴对应长度方向，按宽度缩放以连续覆盖。

- 输入地形材质**图层名称**沿线绘制。保留层随控制点移动自动更新。未分层地形直接应用样条会写入变形。
