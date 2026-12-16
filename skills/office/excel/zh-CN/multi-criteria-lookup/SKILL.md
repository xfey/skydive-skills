---
name: excel-multi-criteria-lookup
title: "多条件查找与区间近似匹配（XLOOKUP / INDEX+MATCH）"
description: "将多个条件相乘定位匹配行，按区间下限或上限设置 XLOOKUP 的匹配模式。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [XLOOKUP, INDEX, MATCH, 多条件查找, 近似匹配, 区间匹配]
sources:
  - title: "XLOOKUP 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/xlookup-function"
  - title: "XLOOKUP with multiple criteria - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/xlookup-with-multiple-criteria"
  - title: "INDEX and MATCH with multiple criteria - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/index-and-match-with-multiple-criteria"
  - title: "XLOOKUP basic approximate match - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/xlookup-basic-approximate-match"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
---

# 多条件查找与区间近似匹配（XLOOKUP / INDEX+MATCH）

**精确匹配** 用等高的 A2:A4、B2:B4 作键列，F2、G2 作条件，C2:C4 作返回列。**近似匹配** 则用 H2 的数值查询另一张区间表。

1. 在 **I2** 输入 `=XLOOKUP(1,($A$2:$A$4=F2)*($B$2:$B$4=G2),$C$2:$C$4,"未匹配")`。两组判断相乘，只有同时满足两个条件的行才为 1。若有多行符合，返回第一行的结果。若要从末行反向查找，把 XLOOKUP 第六个参数设为 `-1`。
2. 等效公式为 `=INDEX($C$2:$C$4,MATCH(1,($A$2:$A$4=F2)*($B$2:$B$4=G2),0))`。MATCH 返回相对位置，找不到时返回 `#N/A`。编辑引用时用 Cmd+T（Windows F4）切换锁定方式。

![仅第二行的两个判断结果相乘为 1](./assets/match.svg)

3. 区间匹配时，K2:K4 填下限 **1、10、50**，L2:L4 填返回值 **0%、5%、12%**。使用 MATCH 模式 1 前同时选中两列，按下限执行 `数据 > 排序 > 升序`。
4. J2 输入 `=XLOOKUP(H2,$K$2:$K$4,$L$2:$L$4,NA(),-1)`。匹配模式 `-1` 表示精确值或下一个较小值。查上限用 `1`，仅精确匹配用 `0`。
5. 下限升序时，`=INDEX($L$2:$L$4,MATCH(H2,$K$2:$K$4,1))` 对 37 返回 5%，对 50 返回 12%，低于首项返回 `#N/A`。此处 MATCH 和 XLOOKUP 的模式参数符号相反。

![不超过 37 的最大下限是 10](./assets/tiers.svg)
