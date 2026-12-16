---
name: qgis-filters-selection
title: "提供程序过滤、属性表过滤与临时选择"
description: "限定图层对外提供的记录，或只缩小表中显示和操作的行集。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["提供程序的要素过滤", "表格过滤", "选择集", "查询构建器"]
sources:
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#source-properties"
  - title: "QGIS 3.44 · 属性表"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/attribute_table.html#filtering-features"
---

# 提供程序过滤、属性表过滤与临时选择

同一条件在提供程序查询、属性表和选择操作中的作用范围不同。

1. 在支持过滤的矢量图层按 **⌘F**（**Ctrl+F**）打开 **图层 → 过滤**。在 **查询构建器** 测试 `"code" IS NOT NULL` 等提供程序子句，省去开头的 `WHERE`。

2. **图层属性 → 源** 中的 **提供程序的要素过滤** 同时限制绘制、计数和数据处理输入。清空子句可重新读取其余记录。

![条件作用范围](./assets/controls.svg)

3. 按 **F6**，用表格左下角的过滤器缩小显示行集。表格表达式可使用提供程序语法不支持的 QGIS 函数。

4. 按 **⌘F3**（**Ctrl+F3**）在可读要素中选出匹配项。数据处理对话框中需勾选 **仅选中的要素** 才会只传入选集。
