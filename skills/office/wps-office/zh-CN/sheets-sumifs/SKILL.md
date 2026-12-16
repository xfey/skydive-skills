---
name: wps-office-sheets-sumifs
title: "SUMIFS 多条件与日期边界"
description: "对齐求和与条件区域，用单元格值构造开闭区间。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "SUMIFS", "日期范围", "多条件求和"]
sources:
  - title: "巧用SUMIFS函数 多条件求和-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/150.html"
  - title: "Use SUMIFS function with multiple criteria"
    url: "https://www.wps.com/academy/use-sumifs-function-with-multiple-criteria/1861462/"
---

# SUMIFS 多条件与日期边界

表格中点 **插入函数**，搜索 `SUMIFS` 打开参数框。第一项指定待加总的数值区域。

1. 每个条件区域配一个条件。`=SUMIFS(C2:C99,A2:A99,E2,B2:B99,">0")` 只加总 A 等于 E2 且 B 为正的行所对应的 C 值。

2. 各区域大小相同且从同一条记录开始。整列引用混用较短区间可能报错。

![下界 · 上界 · SUMIFS](./assets/sheets-sumifs.svg)

3. A 列含时间时用 `=SUMIFS(C2:C99,A2:A99,">="&E2,A2:A99,"<"&F2)`。F2 填下一期首日，末日全天都能计入。

4. 下拉复制时用美元符锁定源区域，期间参数保留相对引用。文本日期需先转为真实日期值。
