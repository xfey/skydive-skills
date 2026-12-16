---
name: qgis-field-calculator
title: "字段计算器更新与虚拟字段"
description: "选择写入固定结果或保留动态表达式，并控制赋值行范围。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["更新现有字段", "新建字段", "虚拟字段", "字段计算器", "仅更新选中的要素"]
sources:
  - title: "QGIS 3.44 · 属性表"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/attribute_table.html#using-the-field-calculator"
  - title: "QGIS 3.44 · 表达式构建器"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/expressions/expression.html#writing-an-expression"
---

# 字段计算器更新与虚拟字段

提供程序字段保存数值。虚拟字段把表达式存入图层定义，读取时求值。

1. 按 **F6** 后按 **⌘I**（**Ctrl+I**）打开 **字段计算器**，查看 **仅更新选中的要素**。要整层计算需取消勾选。新建实体字段中未参与计算的行通常为空值。

2. 选 **新建字段** 并设置名称与输出类型。小数比值可写 `CASE WHEN "total" > 0 THEN 1.0 * "part" / "total" END`。不满足条件时返回 NULL。

![计算结果的保存位置](./assets/controls.svg)

3. 选 **更新现有字段** 一次替换原值。字段类型限制结果类型。应用后保存图层编辑，写入数据源。

4. 勾选 **新建虚拟字段**，可使 `$area` 等派生值随编辑变化。保存工程保留公式，导出图层可固化当前结果。
