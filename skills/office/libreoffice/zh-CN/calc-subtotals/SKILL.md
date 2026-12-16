---
name: libreoffice-calc-subtotals
title: "分类汇总与嵌套分级显示"
description: "按组插入汇总公式，分级折叠明细行。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "分类汇总", "分组", "分级显示"]
sources:
  - title: "Using Subtotals Tool"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/subtotaltool.html"
  - title: "第 1 组、第 2 组和第 3 组"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12050100.html"
  - title: "选项"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12050200.html"
---

# 分类汇总与嵌套分级显示

选中含标签的区域，选择`数据 > 分类汇总`。Calc 会在数据中插入汇总行。

1. 在第一组中指定分组字段，勾选要汇总的各列，分别选择求和或平均值等函数。

2. 用第二组、第三组建立嵌套层级。最外层分组放在第一组。

![一级 · 二级 · 三级](./assets/calc-subtotals.svg)

3. 相同键分散时在选项中启用预排序。若不排序，各段连续记录可能分别成组。

4. 用分级显示按钮折叠明细。重新打开**分类汇总**并执行移除可清理生成的汇总行及分组。
