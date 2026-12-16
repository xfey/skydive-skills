---
name: excel-conditional-formatting-rows
title: "用条件格式整行标记逾期发票并突出重复编号"
description: "用混合引用区分逾期和临近到期的整行记录，再叠加重复编号的加粗规则。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [条件格式, 混合引用, TODAY, COUNTIF, 重复值, 到期提醒]
sources:
  - title: "使用条件格式突出显示 Excel 中的信息 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/use-conditional-formatting-to-highlight-information-in-excel"
  - title: "在 Excel for Mac 中使用公式来应用条件格式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/use-a-formula-to-apply-conditional-formatting-in-excel-for-mac"
  - title: "Highlight entire rows - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/highlight-entire-rows"
---

# 用条件格式整行标记逾期发票并突出重复编号

**A:D** 依次是发票编号、客户、到期日、状态，数据从第 **2** 行开始。到期日使用 Excel 日期值，已结清的状态填 **已付**。

1. 从 **A2** 拖到 **D200**，让 A2 成为活动单元格。选 `开始 > 条件格式 > 新建规则`。Mac 先将 **样式** 设为 **经典**。选 **使用公式确定要设置格式的单元格**。
2. 输入 `=AND(ISNUMBER($C2),$C2<TODAY(),$D2<>"已付")`。点 **格式**（Mac 选 **自定义格式**），设红色填充。`$` 锁定 C、D 两列，行号随记录从 2 递增到 200。

![每一列都判断当前行的到期日和状态](./assets/anchors.svg)

3. 对同一区域新建橙色填充规则 `=AND(ISNUMBER($C2),$C2>=TODAY(),$C2<TODAY()+7,$D2<>"已付")`，覆盖今天及接下来的 6 天。两条规则都跳过空日期。
4. 只选 **A2:A200**，新建规则 `=AND($A2<>"",COUNTIF($A$2:$A$200,$A2)>1)`，字体设为 **加粗**。重复编号首次出现时也会加粗。
5. 打开 `开始 > 条件格式 > 管理规则`，核对 **应用于**。两条填充规则为 `=$A$2:$D$200`，字体规则为 `=$A$2:$A$200`。取消勾选 **如果为真则停止**，让逾期行也能突出重复编号。

![逾期记录整行变红，重复的发票编号同时加粗](./assets/invoices.svg)
