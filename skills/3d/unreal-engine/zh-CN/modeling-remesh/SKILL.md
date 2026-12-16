---
name: unreal-engine-modeling-remesh
title: "重新网格化、简化与UV投射"
description: "重新分布三角面、控制面数预算并重建投射纹理坐标。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Remesh", "Simplify", "Project UVs"]
sources:
  - title: "Epic Games · 虚幻引擎中的建模工具"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/modeling-tools-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的建模模式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/modeling-mode-in-unreal-engine?application_version=5.6"
---

# 重新网格化、简化与UV投射

**建模模式 → 网格体 → 重新网格化 · ⇧5（Shift+5）**

重新分布三角面、控制面数预算并重建投射纹理坐标。

- 在**重新网格化**中设置目标边长或三角形数量。边越短密度越高，启用线框预览检查分布。

- 用边界和接缝约束限制移动。重新投射会将新顶点拉回输入表面附近。接受后再切换工具。

- 用**简化**减面。目标50%表示尝试保留输入三角形的一半。约束可能使实际结果高于目标。

![重新网格化 / 均匀边 · 简化 / 减面 · 投射UV / 坐标](./assets/controls.svg)

- 打开 **UV → 投射UV**。选择UV通道，平面适合平坦表面，圆柱适合环绕，盒体适合多个朝向。

- 调整投射控件，检查接缝两侧棋盘格大小。投射可能产生重叠岛，烘焙光照需另建通道展开打包。
