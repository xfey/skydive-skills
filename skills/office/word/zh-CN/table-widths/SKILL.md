---
name: word-table-widths
title: "首选宽度、自动调整与列宽联动"
description: "选择列宽策略，限制表格总宽并控制拖动列线时相邻列的变化。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["自动调整", "首选宽度", "固定列宽", "单元格边距"]
sources:
  - title: "设置或更改表格属性 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/security-privacy/set-or-change-table-properties"
  - title: "调整表格、列或行的大小 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/resize-a-table-column-or-row"
  - title: "Word 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/word/keyboard-shortcuts-in-word"
---

# 首选宽度、自动调整与列宽联动

**首选宽度**是宽度目标，**自动调整**决定内容或可用宽度变化时如何重新分配空间。

1. 在`表格布局 > 自动调整`中，**根据内容自动调整表格**按内容分配列宽，**根据窗口自动调整表格**适配版心，**固定列宽**防止输入内容时自动变宽。

2. 打开`表格属性 > 表格`，用固定单位或百分比设**首选宽度**。**选项**可设单元格边距和自动重设尺寸。内边距会占用列内空间。

![三种列宽策略](./assets/table-widths.svg)

3. 直接拖表内列线会在相邻两列间调配宽度。按住 Shift 拖动可保留右侧列宽、改变总宽。按住 ⌥（Alt）可精细定位。

4. 只选需要等宽的列，点**平均分布各列**。折行内容被截断时，把**行**的高度条件从**固定值**改为**最小值**。
