---
name: unreal-engine-landscape-sculpt
title: "地形编辑层与雕刻笔刷"
description: "分开调节整体起伏、侵蚀与局部修整。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["地形", "Landscape Sculpt", "Edit Layers", "Erosion"]
sources:
  - title: "Epic Games · 虚幻引擎中的地形雕刻模式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/landscape-sculpt-mode-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎地形编辑层"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/landscape-edit-layers-in-unreal-engine?application_version=5.6"
---

# 地形编辑层与雕刻笔刷

**地形模式 → 雕刻 → 编辑层 · ⇧2（Shift+2）**

分开调节整体起伏、侵蚀与局部修整。

- 在分层地形中添加并命名图层。绘制前选中对应行，用锁保护已有内容，用眼睛图标隔离贡献。

- **雕刻**用左键抬高，Shift+左键压低。笔刷大小决定范围，衰减柔化边缘，工具强度控制速率。

- **平滑**平均邻近高度。**平整**在开始笔触时采样高度，也可启用平整目标固定高程。

![编辑层 / 隔离 · 雕刻 / 升降 · 平滑 / 平均](./assets/controls.svg)

- **侵蚀**按坡度重新分布物质，**水力侵蚀**模拟降雨与泥沙流动。迭代越多，累计变化越强。

- 调节该层雕刻 **Alpha** 缩放贡献。折叠图层会合并结果，无法再单独调节。
