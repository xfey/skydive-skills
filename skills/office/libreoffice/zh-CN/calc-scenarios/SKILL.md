---
name: libreoffice-calc-scenarios
title: "方案与输入值快照"
description: "为同一批单元格保存多组输入值并随时切换。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "方案", "复制回", "导航器"]
sources:
  - title: "使用方案"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/scenario.html"
  - title: "创建方案"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/06050000.html"
---

# 方案与输入值快照

选中需要变化的输入格。按住 `⌘`（`Ctrl`）可选不连续区域，再选择`工具 > 方案`。

1. 为当前数值命名并添加说明。启用可见边框可显示方案选择器。

2. **复制回**会把后续修改保存到当前方案。保留基准值时应关闭此项。

![方案甲 · 方案乙 · 切换](./assets/calc-scenarios.svg)

3. 在相同单元格输入另一组数值并新建方案。依赖公式保留在工作表中，切换时重新计算。

4. 用边框列表或导航器的方案视图切换方案。右击导航器条目可修改属性或删除方案。
