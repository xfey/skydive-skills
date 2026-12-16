---
name: pages-cell-rules
title: "自定义单元格格式与条件高亮标记"
description: "区分数值显示格式与按顺序改变单元格外观的规则。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["数据格式", "自定义格式", "条件高亮标记", "合并规则"]
sources:
  - title: "在 Mac 上的 Pages 文稿中有条件地高亮标记单元格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan1c959548d/14.4/mac/1.0"
  - title: "在 Mac 上的 Pages 文稿中创建自定义表格单元格格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan090042718/mac"
  - title: "在 Mac 上的 Pages 文稿中格式化日期、货币等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan0e0aa7b51/15.2/mac/1.0"
---

# 自定义单元格格式与条件高亮标记

区分数值显示格式与按顺序改变单元格外观的规则。

1. 选中单元格，选取`格式 > 单元格 > 数据格式 > 创建自定义格式`。命名并选择数字、日期与时间或文本类型。

2. 将符号拖入格式栏。通过符号箭头设置位数和分隔符。在数字符号后键入单位可显示后缀，同时保留数值输入。

3. 需要根据数值变色时，使用`单元格 > 条件高亮标记 > 添加规则`。按数据选择规则类型，输入阈值或用单元格引用按钮比较两个单元格。

![存储值（数值），自定义格式（文字后缀），条件规则（首个匹配项优先）](./assets/diagram.svg)

4. 选取“自定义样式”设定填充、字体颜色或粗细。首条匹配规则决定结果。同时满足两条规则时，将条件更具体的规则拖到上方。

5. 要复用规则，同时选中来源和目标单元格，选取`显示高亮标记规则 > 合并规则`。若要改变显示模式本身，则用“编辑自定义格式”。
