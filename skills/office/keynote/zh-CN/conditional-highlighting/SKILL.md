---
name: keynote-conditional-highlighting
title: "条件高亮标记、规则优先级与单元格比较"
description: "用动态阈值比较数据，在多个表格单元格之间合并规则。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["条件高亮标记", "单元格引用", "自定义样式", "合并规则"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中有条件地高亮标记单元格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tan7919debab/mac"
  - title: "在 Mac 上的 Keynote 讲演中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanfb0588a84/15.4/mac/1.0"
---

# 条件高亮标记、规则优先级与单元格比较

用动态阈值比较数据，在多个表格单元格之间合并规则。

1. 选择单元格，打开`格式 > 单元格 > 条件高亮标记 > 添加规则`。按数据选择数字或日期等规则类型。

2. 选比较方式并输入阈值。对于动态阈值，点按**单元格引用**，选取对照单元格或键入地址。

3. 用预设或**自定义样式**设置字体颜色、粗细和单元格填充。点按**完成**。

![单元格引用（B2 > C2），首条匹配（从上到下），合并规则（所选单元格）](./assets/diagram.svg)

4. 多条规则同时成立时以第一条为准。拖移规则名称，将 `>90` 等较窄条件放在 `>70` 等较宽条件上方。

5. 同时选中来源和目标单元格，选`单元格 > 显示高亮标记规则 > 合并规则`。通过**高级选项**可清除所选范围内的全部规则。
