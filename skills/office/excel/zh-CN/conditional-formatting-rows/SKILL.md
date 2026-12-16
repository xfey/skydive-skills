---
name: excel-conditional-formatting-rows
title: "条件格式公式：混合引用整行高亮与多规则优先级"
description: "用混合引用按行判断，设置规则应用范围，控制填充色与字体规则的优先级和叠加方式。"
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
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
---

# 条件格式公式：混合引用整行高亮与多规则优先级

公式规则以活动单元格为基准逐格计算。以 A2:D200 为例，A 列为键值，C 列为日期，D 列为状态。

1. 从 **A2** 拖到 **D200**，让 A2 成为活动单元格。选 `开始 > 条件格式 > 新建规则`。Mac 先将 **样式** 设为 **经典**。选 **使用公式确定要设置格式的单元格**。
2. 输入 `=AND(ISNUMBER($C2),$C2<TODAY(),$D2<>"关闭")`。点 **格式**（Mac 选 **自定义格式**），设红色填充。`$` 锁定 C、D 两列，行号随记录从 2 递增到 200。编辑公式时选中引用，按 **Cmd+T**（Windows **F4**）循环切换引用类型。

![每一列都判断当前行的日期和状态](./assets/anchors.svg)

3. 对同一区域新建橙色填充规则 `=AND(ISNUMBER($C2),$C2>=TODAY(),$C2<TODAY()+7,$D2<>"关闭")`，覆盖今天及接下来的 6 天。两条规则都跳过空日期。
4. 只选 **A2:A200**，新建规则 `=AND($A2<>"",COUNTIF($A$2:$A$200,$A2)>1)`，字体设为 **加粗**。重复编号首次出现时也会加粗。
5. 打开 `开始 > 条件格式 > 管理规则`，核对 **应用于**，用箭头调整顺序。填充色冲突时靠上的规则优先。取消勾选 **如果为真则停止**，让后续规则仍可叠加粗体。

![整行填充和重复键加粗可以同时生效](./assets/invoices.svg)
