---
name: libreoffice-calc-freeze-split
title: "冻结表头与拆分窗格"
description: "固定行列标题或独立滚动相距较远的区域。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "冻结行列", "拆分窗口", "窗格"]
sources:
  - title: "行或列作为标题固定"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/line_fix.html"
  - title: "在每一页上打印行或列"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/print_title_row.html"
---

# 冻结表头与拆分窗格

选中需要保持可见的标题区域右下方紧邻的单元格。

1. 选择`视图 > 冻结行列`。选 C3 时固定第 1 至 2 行及 A、B 列。

2. 只固定首行或首列可用`视图 > 冻结单元格`。要更改边界先取消冻结。

![单元格 C3 · 冻结 · 拆分](./assets/calc-freeze-split.svg)

3. 选`视图 > 拆分窗口`可分别滚动窗格。拖动分隔条改变分界，再次执行命令可移除。

4. 拆分与冻结不能同时使用。打印标题另在`格式 > 打印区域 > 编辑`中设置。
