---
name: excel-multi-criteria-lookup
title: "双条件查单价，再按数量匹配阶梯折扣"
description: "用 XLOOKUP 或 INDEX/MATCH 同时匹配商品和尺码，再按数量下限近似匹配折扣。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [XLOOKUP, INDEX, MATCH, 多条件查找, 近似匹配, 阶梯折扣]
sources:
  - title: "XLOOKUP 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/xlookup-function"
  - title: "XLOOKUP with multiple criteria - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/xlookup-with-multiple-criteria"
  - title: "INDEX and MATCH with multiple criteria - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/index-and-match-with-multiple-criteria"
  - title: "XLOOKUP basic approximate match - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/xlookup-basic-approximate-match"
---

# 双条件查单价，再按数量匹配阶梯折扣

**A2:C4** 依次存商品、尺码、单价。**F2** 输入商品，**G2** 输入尺码，**H2** 输入订购数量。三个查找区域的行数要一致。

1. 在 **I2** 输入 `=XLOOKUP(1,($A$2:$A$4=F2)*($B$2:$B$4=G2),$C$2:$C$4,"未匹配")`。两组判断相乘，只有同时满足两个条件的行才为 1。若有多行符合，返回第一行的单价。
2. 也可用 `=INDEX($C$2:$C$4,MATCH(1,($A$2:$A$4=F2)*($B$2:$B$4=G2),0))`。Microsoft 365 直接按 **Return**（Windows **Enter**）。MATCH 返回相对位置，找不到时返回 `#N/A`。

![只有第 2 条记录同时满足商品为短袖、尺码为 M](./assets/match.svg)

3. **K2:K4** 填数量下限 **1、10、50**，**L2:L4** 填折扣率 **0%、5%、12%**。连表头一起选中两列，选 `数据 > 排序`，按数量下限 **升序** 排列。
4. 将 **J2** 设为 **百分比**，输入 `=XLOOKUP(H2,$K$2:$K$4,$L$2:$L$4,NA(),-1)`。第 5 个参数 `-1` 表示精确匹配或取相邻的较小值。**37** 件优惠 **5%**，**50** 件优惠 **12%**，**0** 件返回 `#N/A`。下限升序时也可用 `=INDEX($L$2:$L$4,MATCH(H2,$K$2:$K$4,1))`。
5. **M2** 输入 `=IF(ISNUMBER(I2),ROUND(H2*I2*(1-J2),2),I2)`。37 件 M 码短袖，单价 20，折后总额为 **703.00**。

![37 件落在 10 和 50 之间，按下限 10 取折扣率](./assets/tiers.svg)
