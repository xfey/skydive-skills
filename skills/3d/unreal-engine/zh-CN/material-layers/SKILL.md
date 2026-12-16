---
name: unreal-engine-material-layers
title: "材质图层堆栈、混合资产与Substrate板层"
description: "区分可在实例中编辑的图层堆栈与Substrate散射运算。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "Material Layers", "Material Attributes", "Substrate"]
sources:
  - title: "Epic Games · 在虚幻引擎中使用材质图层"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/using-material-layers-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的Substrate材质概述"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/overview-of-substrate-materials-in-unreal-engine?application_version=5.5"
---

# 材质图层堆栈、混合资产与Substrate板层

**材质编辑器 → 选中主节点 → 细节 → 使用材质属性**

区分可在实例中编辑的图层堆栈与Substrate散射运算。

- 将 **Material Attribute Layers** 接入材质属性。在节点上指定默认背景图层。

- 创建**材质图层**资产，用 Set Material Attributes 设置表面。在层内开放参数，供多个堆栈复用。

- **材质图层混合**接收底层和顶层属性。用遮罩驱动 BlendMaterialAttributes 的Alpha，0取底层，1取顶层。

![图层 / 属性 · 混合 / 遮罩0–1 · 板层 / 散射](./assets/controls.svg)

- 在材质实例中打开**图层参数**。添加图层、指定混合、调整顺序并展开各层覆盖值。改变堆栈可能编译着色器。

- 在**项目设置 → 渲染 → Substrate**启用后，Slab BSDF节点接入Front Material。水平混合控制覆盖比例，垂直分层叠加散射。启用后需重启并编译着色器。

- 保存转换后的图表前保留原始材质资产。把旧输入转换成Substrate节点并保存后，关闭Substrate可能使该图表无法使用。
