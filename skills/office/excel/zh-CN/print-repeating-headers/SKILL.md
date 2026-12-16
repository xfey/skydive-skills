---
name: excel-print-repeating-headers
title: "页面设置：打印区域、重复标题与单页宽度缩放"
description: "设置顶端标题行，限制横向页数并保留纵向分页，区分自动缩放与手动分页符。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [打印区域, 打印标题, 顶端标题行, 页面设置, 缩放, 分页]
sources:
  - title: "设置或清除工作表上的打印区域 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/set-or-clear-a-print-area-on-a-worksheet"
  - title: "在 Excel for Mac 中打印工作表的一部分 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/print-part-of-a-sheet-in-excel-for-mac"
  - title: "在每个打印页上重复特定的行或列 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/repeat-specific-rows-or-columns-on-every-printed-page"
  - title: "在 Excel for Mac 中打印每页上的标题或标题 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/print-headings-or-titles-on-every-page-in-excel-for-mac"
  - title: "缩放工作表大小以在 Excel for Mac 中打印 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/scale-the-sheet-size-for-printing-in-excel-for-mac"
  - title: "缩放工作表 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/scale-a-worksheet"
---

# 页面设置：打印区域、重复标题与单页宽度缩放

打印区域决定输出范围，打印标题指定每页重复的行列，缩放设置决定分页。示例区域为 A1:H240，前两行为标题。

1. 选 **A1:H240**。Mac 选 `文件 > 打印区域 > 设置打印区域`，Windows 选 `页面布局 > 打印区域 > 设置打印区域`。选一个连续区域即可，分散的打印区域会分别起页。
2. Mac 选 `页面布局 > 页面设置 > 工作表`，Windows 选 `页面布局 > 打印标题`。在 **打印标题** 下将 **顶端标题行** 设为 `$1:$2`。若从第二页起只需重复列标题，改填 `$2:$2`。

![打印范围限定为 A 到 H 列，前两行为重复标题](./assets/area.svg)

3. 在 `页面布局 > 纸张方向` 选 **横向**。Mac 打开 `页面设置 > 页面 > 调整为`，设 **1 页宽、0 页高**，0 表示不限高度。Windows 在 `页面布局 > 调整为合适大小` 中设 **宽度 1 页**、**高度 自动**。
4. 按 **Cmd+P**（Windows **Ctrl+P**），预览第 2 页。两行标题下面应接续上页末尾的数据。若选 **将工作表调整为一页**，240 行都会被压缩到一页。

![横向限制为一页，纵向自然分页，每页保留两行标题](./assets/pages.svg)

标题行输入框变灰时，先取消工作表组合，单击单元格退出图表选择状态。按页数缩放会忽略手动分页符。需要固定分页位置时，改用 **缩放比例** 并指定百分比。
