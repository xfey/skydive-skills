---
name: unreal-engine-modeling-polygroups
title: "多边形组编辑与网格体布尔运算"
description: "在关卡中编辑面区域并组合相交网格体。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Modeling Mode", "PolyGroup Edit", "Boolean"]
sources:
  - title: "Epic Games · 虚幻引擎中的建模模式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/modeling-mode-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的建模工具"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/modeling-tools-in-unreal-engine?application_version=5.6"
---

# 多边形组编辑与网格体布尔运算

**模式下拉菜单 → 建模模式 → 建模 → 多边形组编辑 · ⇧5（Shift+5）**

在关卡中编辑面区域并组合相交网格体。

- 缺少该模式时，在编辑 → 插件启用 **Modeling Tools Editor Mode**。若只改共享几何体中的一份，先复制网格体资产。

- 必要时用**生成多边形组**按角度划分三角面。多边形组编辑将每个着色区域视作可选面。

- 选中区域 → **挤压**增加侧面。选择组边 → **倒角**，接受前调整距离与细分。

![多边形组 / 选面 · 挤压 / 侧壁 · A − B / 差集](./assets/controls.svg)

- 选择两个封闭网格体 → **建模 → 布尔**。并集组合体积，交集保留重叠体积，差集从一个操作数减去另一个。

- 预览中确认A/B顺序和输出目标。**接受**写入结果并按选项处理输入对象，**取消**放弃预览。
