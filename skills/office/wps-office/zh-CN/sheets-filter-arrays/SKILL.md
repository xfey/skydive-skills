---
name: wps-office-sheets-filter-arrays
title: "FILTER 动态数组与溢出阻塞"
description: "按行构造筛选条件，清理自动扩展的结果区。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "FILTER", "源数据", "阻塞", "溢出"]
sources:
  - title: "什么是数组公式？什么是动态数组公式？"
    url: "https://help.wps.cn/c/et-gsyhs/2117185590493888514"
  - title: "表格文件使用公式提示SPILL，怎么解决？"
    url: "https://help.wps.cn/c/et-gsyhs/2117185588883275778"
  - title: "How to use the FILTER Function"
    url: "https://www.wps.com/academy/how-to-use-the-filter-function/1863250/"
---

# FILTER 动态数组与溢出阻塞

在支持动态数组的表格版本中选空白目标格，在编辑栏输入 `=FILTER`，按 Tab 接受函数提示。

1. 输入 `=FILTER(A2:C50,C2:C50>0,"—")` 后回车。条件区域逐行对应源数据。

2. 条件相乘表示“且”，如 `(B2:B50=E2)*(C2:C50>0)`。条件相加后大于零表示“或”。

![源数据 · 阻塞 · 溢出](./assets/sheets-filter-arrays.svg)

3. 公式只在左上角编辑，结果可向下扩展并占三列。最后一个参数指定无匹配时显示的值。

4. 遇到 `#SPILL!`，清理结果区的占用值或合并单元格，也可移动公式。若版本无此函数，可用 `数据 > 筛选`。
