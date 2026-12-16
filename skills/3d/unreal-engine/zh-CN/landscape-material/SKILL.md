---
name: unreal-engine-landscape-material
title: "坡度自动混合与绘制图层信息"
description: "把程序化坡度遮罩与归一化或独立绘制权重结合。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["地形", "LandscapeLayerBlend", "Layer Info", "WorldAlignedBlend"]
sources:
  - title: "Epic Games · 虚幻引擎中的地形材质"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/landscape-materials-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎地形绘制模式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/landscape-paint-mode-in-unreal-engine?application_version=5.6"
---

# 坡度自动混合与绘制图层信息

**材质图表 → LandscapeLayerBlend → 细节 → 图层 → +**

把程序化坡度遮罩与归一化或独立绘制权重结合。

- 颜色与法线混合节点使用一致的图层名。在地形Actor的**地形材质**中指定材质。

- 用 **WorldAlignedBlend** 的Alpha驱动Lerp分离平地与陡坡。偏差移动过渡，锐度收窄过渡。将结果接入基础层。

- **LB权重混合**共用权重，**LB高度混合**增加高度输入打散过渡。保留稳定的基础贡献，避免总权重为零导致黑斑。

![坡度 / 自动 · 权重 / 共享总量 · 透明度 / 独立](./assets/controls.svg)

- 地形 → 绘制 → 目标图层 → **+ → 权重混合图层**创建共享权重的图层信息。右键基础层 → **填充图层**。

- 独立叠加用 **LB Alpha混合**配合**非权重混合图层**。图层信息定义绘制权重关系，编辑层管理非破坏性叠加。
