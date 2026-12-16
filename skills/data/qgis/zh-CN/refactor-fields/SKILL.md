---
name: qgis-refactor-fields
title: "重构字段的映射与类型转换"
description: "在独立输出中重排、重命名字段，转换类型与数值。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["重构字段", "源表达式", "字段映射", "类型转换"]
sources:
  - title: "QGIS 3.44 · 矢量表"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectortable.html#refactor-fields"
  - title: "QGIS 3.44 · 表达式构建器"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/expressions/expression.html"
---

# 重构字段的映射与类型转换

每个映射行定义一个输出列，源表达式仍引用输入字段结构。

1. 在 **数据处理 → 工具箱** 搜 **重构字段** 并指定矢量输入。可从输入映射开始，也可加载模板图层字段统一输出结构。

2. 上下移动行可重排列，移除多余行并修改输出名。删除映射会保留原始数据中的源列。

![映射行生成输出列](./assets/controls.svg)

3. 在 **源表达式** 用 `to_int("code")` 转整数，或用 `trim("code")` 整理文本标识。前导零有意义时保留文本。可用 `try(to_int("code"), NULL)` 处理转换失败。

4. 设置匹配的目标类型及提供程序支持的长度或精度。运行生成新表。输入的约束与控件设置可能需要在输出上另行定义。
