---
name: qgis-expression-context
title: "表达式取值、空值处理与聚合范围"
description: "读取字段，区分字符串与变量，在正确的要素上下文中计算空间聚合。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["外层要素", "过滤", "聚合", "按表达式选择要素", "字段和值"]
sources:
  - title: "QGIS 3.44 · 表达式构建器"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/expressions/expression.html#the-expression-string-builder"
  - title: "QGIS 3.44 · 表达式函数"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/expressions/functions_list.html#aggregate"
---

# 表达式取值、空值处理与聚合范围

表达式的上下文由调用窗口提供，进入聚合过滤条件时当前要素可能变化。

1. 按 **⌘F3**（**Ctrl+F3**）打开 **按表达式选择要素**。在 **字段和值** 选字段，用 **十个样例** 快速取样或 **所有唯一值** 查看去重结果，双击插入。

2. 用 `"name"` 表示字段，`'name'` 表示字面文本，`@map_scale` 表示上下文变量。用 `IS NULL` 判空。`coalesce("name",'')` 将 NULL 换成空字符串。

![嵌套表达式上下文](./assets/controls.svg)

3. 在面图层输入 `aggregate('points','count',1,filter:=within($geometry,geometry(@parent))) > 0`，把 points 换成实际点层名。该式选出内部至少有一个点的面。

4. 过滤条件内的 `$geometry` 是候选点，`@parent` 是外层面要素。在计算器中去掉 `> 0` 即可返回计数本身。预览一次计算一个要素。
