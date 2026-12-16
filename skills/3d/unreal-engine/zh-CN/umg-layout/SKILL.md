---
name: unreal-engine-umg-layout
title: "UMG流式面板、网格与尺寸约束"
description: "通过父级插槽与单子项容器分配可用空间。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["蓝图界面", "Horizontal Box", "Vertical Box", "Overlay", "Grid Panel", "Size Box", "Scale Box"]
sources:
  - title: "Epic Games · UMG UI设计器快速入门"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/umg-ui-designer-quick-start-guide-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · 虚幻引擎UMG中的控件蓝图"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/widget-blueprints-in-umg-for-unreal-engine?application_version=5.6"
---

# UMG流式面板、网格与尺寸约束

**控件蓝图 → 设计器 → 控件板 → 面板**

通过父级插槽与单子项容器分配可用空间。

- 拖入**水平框**或**垂直框**。自动按排列方向使用期望尺寸，填充按权重分配剩余空间。

- 两个填充插槽权重为1和2时分别取得剩余空间的三分之一和三分之二。插槽内边距在对齐前预留空间。

- **覆盖层**按层级顺序叠放。**网格面板**用行列定位，跨度可跨多个单元格。统一网格使用等大单元格。

![框 / 排列 · 网格 / 单元格 · 大小框 / 约束](./assets/controls.svg)

- 右键子项 → **包裹方式 → 大小框（Size Box）**。宽高覆盖指定期望尺寸，空间不足仍受父级限制。

- 用**缩放框（Scale Box）**包裹内容。适应缩放保持宽高比并完全放入，填充缩放可能单轴溢出，按需设置父级裁剪。
