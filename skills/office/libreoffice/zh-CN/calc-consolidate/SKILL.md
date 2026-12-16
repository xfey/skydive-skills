---
name: libreoffice-calc-consolidate
title: "按位置或标签合并计算"
description: "将多个区域汇总到新位置，可保留源数据链接。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "合并计算", "行标签", "源数据链接"]
sources:
  - title: "合并计算数据"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/consolidate.html"
  - title: "合并计算"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12070000.html"
---

# 按位置或标签合并计算

打开`数据 > 合并计算`，选择求和、计数或平均值等函数。

1. 逐个选择源区域并添加到列表。若用标题匹配，应把标题包含在选区内。

2. 布局相同时可不启用标签匹配。相同相对位置的值按位置合并，不考虑标题。

![来源 · 匹配 · 输出](./assets/calc-consolidate.svg)

3. 源数据次序不同时启用行标签或列标签。标签文字相同的行或列会合并计算。

4. 指定目标左上角单元格。**链接到源数据**生成关联明细和汇总公式。未链接时结果为静态值。
