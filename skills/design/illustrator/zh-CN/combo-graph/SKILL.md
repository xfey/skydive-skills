---
name: illustrator-combo-graph
title: "图形工具：数据布局与多系列组合图"
description: "图形数据窗口定义类别与图例，编组选择工具可选中单个系列并单独改变图形类型。"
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

# 图形工具：数据布局与多系列组合图

柱形和折线系列可以共用一个数值轴。保留图形编组才能继续编辑数据表。

1. **建立数据表**　用**柱形图工具**（**J**）拖出图形。在**图形数据**中留空左上角，首行横排系列名，首列纵排类别名。
2. **输入系列**　每个类别一行，每个系列一列数值。纯数字标签用英文双引号括起，按文本处理。点**应用**。

![图例与系列选择 · 两个系列，三个类别 · 通过图例选中系列 B](./assets/setup.svg)

3. **选中单个系列**　长按**直接选择工具**（**A**），选**编组选择工具**。第一次单击图例色块选中图例，再点一次选中该系列的所有柱形。
4. **更改类型**　执行 `对象 > 图形 > 类型`，选**折线图**。同量纲数值可共用数值轴。堆积系列须使用同一轴，堆积高度才有意义。
5. **更新数据**　按 **V** 选中整图，打开 `对象 > 图形 > 数据`，修改数值后点**应用**。取消编组会把图形转为普通图稿，无法再编辑数据表。

![柱形和折线共用数值轴 · 系列 B 改为折线，数值为 40 · 系列 A 第三个值从 35 改为 50](./assets/result.svg)
