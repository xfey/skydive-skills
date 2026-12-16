---
name: unreal-engine-landscape-import
title: "高度图尺寸与地形Z缩放"
description: "让地形采样匹配组件边界和实际高程范围。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["地形", "Landscape", "Heightmap", "Section Size", "Z Scale"]
sources:
  - title: "Epic Games · 在虚幻引擎中导入和导出地形高度图"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/importing-and-exporting-landscape-heightmaps-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中创建地形"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/creating-landscapes-in-unreal-engine?application_version=5.6"
---

# 高度图尺寸与地形Z缩放

**模式 → 地形 → 管理 → 新建地形 → 从文件导入 · ⇧2（Shift+2）**

让地形采样匹配组件边界和实际高程范围。

- 选择16位灰度PNG或R16高度图。核对检测尺寸。分块源文件需确认分块导入提示。

- 每轴顶点数 = 组件数 × 每组件该轴分段数 × 每段四边形数 + 1。共用边只计一次。

- 8个组件、每轴2段、每段63个四边形时共有1009个采样点。XY缩放100对应顶点间距1米。

![1009 / 采样点 · 8 × 2 × 63 / 四边形 · Z 200 / 1024米](./assets/controls.svg)

- 满量程高度图的 **Z缩放约为高程跨度（米）× 100 ÷ 512**。跨度1024米取200。用位置Z对准中间高程。

- 检查预览边界。分块拼接方向有误时查看**翻转Y轴**，在提供选项时启用编辑层，然后导入。
