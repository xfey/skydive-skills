---
name: wps-office-sheets-paste-special
title: "选择性粘贴、运算与转置"
description: "分别粘贴结果或公式，转置行列，批量按常量运算。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "选择性粘贴", "复制", "转置", "乘"]
sources:
  - title: "WPS表格复制粘贴剪切功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2101962058915512321"
  - title: "表格的多种粘贴方式 选择性粘贴-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/332087.html"
  - title: "WPS Sheets Copy, Paste, and Cut Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117075742333513730-wps-sheets-copy-paste-and-cut-feature-guide-for-mac"
  - title: "How to use the paste special function"
    url: "https://www.wps.com/academy/how-to-use-the-paste-special-function/1863217/"
---

# 选择性粘贴、运算与转置

表格中按 `⌘C`（Windows `Ctrl+C`）复制单元格，选中目标首格，点 `开始 > 粘贴 > 选择性粘贴`（Windows `Ctrl+Alt+V`）。复制整个区域才能用到单元格级选项。

1. **数值** 固定当前结果。**公式** 保留计算，相对引用随粘贴位置偏移。需要保留日期或百分比显示时，选同时包含数字格式的选项。

2. 完整对话框中勾选 **转置** 交换行列。2 行 3 列的源区域将占用 3 行 2 列，目标区域要与原区域错开。

![复制 · 转置 · 乘](./assets/sheets-paste-special.svg)

3. 批量运算时先复制含 0.7 的单元格，选中目标数值区，选 **运算 > 乘**。各值变为原来的七成，再次执行会继续乘以 0.7。

4. 需随源数据变化时用 **粘贴链接**。勾选 **跳过空单元格** 可避免用源区域的空白覆盖已有值。
