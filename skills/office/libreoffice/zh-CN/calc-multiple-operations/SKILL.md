---
name: libreoffice-calc-multiple-operations
title: "多重计算与敏感性表"
description: "将行列候选值代入同一公式，无需复制计算模型。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "多重计算", "多重运算", "敏感性分析"]
sources:
  - title: "应用多重计算"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/multioperation.html"
  - title: "多重运算"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12060000.html"
---

# 多重计算与敏感性表

原公式及输入单元格放在输出网格外。选中网格后使用`数据 > 多重计算`。

1. 单变量时纵向列出候选值，连同右侧空白结果列一起选中。公式栏指定原公式单元格。

2. **列输入单元格**指要被纵向候选值替换的原输入格。横向候选值对应**行输入单元格**。

![首行 · 首列 · 内部](./assets/calc-multiple-operations.svg)

3. 双变量时左上角放公式引用，首行与首列分别排列两组候选值，选中整个矩形。

4. 把两个方向分别映射到原输入格。内部各交点计算一对组合，不会覆盖原模型输入。
