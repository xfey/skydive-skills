---
name: unreal-engine-vertex-pivot
title: "临时枢轴点与顶点对顶点摆放"
description: "指定平移的起始角点，决定重新选择后是否保留该枢轴点。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "Pivot Offset", "Vertex Snapping", "MMB"]
sources:
  - title: "Epic Games · 虚幻引擎中的Actor对齐"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/actor-snapping-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎的视口控制方式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/viewport-controls-in-unreal-engine?application_version=5.6"
---

# 临时枢轴点与顶点对顶点摆放

**视口 → 选择Actor → W → 右键菜单 → 枢轴点**

指定平移的起始角点，决定重新选择后是否保留该枢轴点。

- 在目标点按 **⌥（Alt）+ 中键单击**，或用中键拖动变换控件中心。控件移动时几何体保持原位。

- 中键拖动枢轴点时按住 **V**，吸附到源顶点。放大视图以区分相邻角点。

- 保持移动工具激活，按住 **V**，用左键拖动控件，把Actor移动到目标顶点。先松鼠标再松 V。

![中键 / 移动枢轴 · V + 拖动 / 角点重合 · 保存偏移 / 仅当前Actor](./assets/controls.svg)

- 重新选择通常会清除临时枢轴点。取消选择前用**枢轴点 → 设为枢轴点偏移（Set as Pivot Offset）**保留该Actor的偏移。

- **重置枢轴点偏移**恢复资产原点。建模模式的**编辑枢轴点**会更改实例共享的网格体资产。
