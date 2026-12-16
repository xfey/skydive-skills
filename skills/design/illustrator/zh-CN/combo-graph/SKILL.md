---
name: illustrator-combo-graph
title: "用可更新的柱线组合图对比实绩与目标"
description: "通过图例单独选中一个数据系列，把目标值改成折线并保留数据编辑能力。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [柱形图, 折线图, 编组选择, 图形数据]
sources:
  - title: "创建图形"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/visualize-data/create-graphs.html"
  - title: "添加图形标签和数据集"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/visualize-data/add-graph-labels-and-data-sets.html"
  - title: "选择图形部分"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/visualize-data/select-parts-of-a-graph.html"
  - title: "组合不同的图形类型"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/visualize-data/combine-different-graph-types.html"
  - title: "添加图形数据"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/automate-visualize-data/visualize-data/add-graph-data.html"
---

# 用可更新的柱线组合图对比实绩与目标

用柱形表示月销量，折线表示同单位的目标值。两组数据共用一条数值轴。

1. 用**柱形图工具（J）**拖出图形。在**图形数据**中留空左上角，首行其余两格填**实绩、目标**，首列向下填**一月、二月、三月**。
2. 逐行输入 **30 / 40、45 / 40、35 / 40**，点**应用**。每个月应有两根柱子。

![首行数据用作图例，三个月的两组数据，只选目标系列](./assets/setup.svg)

3. 长按**直接选择工具（A）**切换**编组选择工具**。连续点两次目标图例色块，选中整组目标柱后停下。
4. 执行 `对象 > 图形 > 类型`，选**折线图**，将该系列设为橙色。用相同的图例选择方式把实绩柱改为青色。
5. 保持图形编组。按 **V** 选整图，打开 `对象 > 图形 > 数据`，把三月实绩改成 **50** 并点**应用**。末柱会越过目标线。

![两组数据共用数值轴，目标保持在 40，三月从 35 更新到 50](./assets/result.svg)
