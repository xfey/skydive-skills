---
name: unreal-engine-usd-stage
title: "USD舞台合成与资产导入"
description: "检查合成后的图元，决定何时生成虚幻资产。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "USD Stage", "Prim", "Layers"]
sources:
  - title: "Epic Games · 虚幻引擎中的通用场景描述"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/universal-scene-description-in-unreal-engine?application_version=5.6"
---

# USD舞台合成与资产导入

**编辑 → 插件 → USD Importer → 重启 → 窗口 → 虚拟制片 → USD舞台**

检查合成后的图元，决定何时生成虚幻资产。

- 用USD舞台的**文件 → 打开**加载根层。USD舞台Actor在当前关卡中表示该舞台。

- 展开图元层级。选择图元查看属性与变体集。切换变体可能替换整个子树。

- 在**层（Layers）**中指定编辑目标后再写覆盖值。强层的属性意见可能遮蔽弱层中的更改。

![图元 / 层级 · 层 / 覆盖 · 导入 / 原生资产](./assets/controls.svg)

- 舞台编辑可能改动外部USD文件。单独保存需要的层更改，仅保存关卡无法归档源舞台。

- **操作 → 导入**将舞台转换为资产和关卡Actor。内容浏览器的导入仅生成资产。按需选择目标目录和导入类别。
