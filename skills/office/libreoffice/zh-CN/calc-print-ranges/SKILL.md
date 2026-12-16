---
name: libreoffice-calc-print-ranges
title: "打印区域与分页预览"
description: "定义要打印的区域，重复行列标题并移动分页边界。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "打印区域", "分页模式", "重复行"]
sources:
  - title: "使用电子表格中的打印范围"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/printranges.html"
  - title: "在每一页上打印行或列"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/print_title_row.html"
  - title: "定义打印的页数"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/print_exact.html"
---

# 打印区域与分页预览

在 Calc 中选中待打印单元格，选择`格式 > 打印区域 > 定义`。

1. 定义会替换当前工作表原有打印区域。用**添加**可另设独立打印的区域。

2. 在**编辑**中指定重复行（如 `$1:$2`）或重复列（如 `$A:$B`）。屏幕冻结不影响打印。

![定义 · 重复行 · 分页模式](./assets/calc-print-ranges.svg)

3. 打开`视图 > 分页模式`查看页码与边界线。拖动内部边界重新分配各页单元格。

4. 在`格式 > 页面样式 > 工作表`中调整缩放。限定一页宽而不限制高度，可让长表纵向续页。
