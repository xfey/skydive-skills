---
name: qgis-joins-relations
title: "属性连接、计算副本与一对多关系"
description: "引用单条查找值，或在父表单中显示所有关联的子记录。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["连接", "字段计算器", "关系", "外键", "连接字段"]
sources:
  - title: "QGIS 3.44 · 连接与关系"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/joins_relations.html"
  - title: "QGIS 3.44 · 属性表"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/attribute_table.html#using-the-field-calculator"
---

# 属性连接、计算副本与一对多关系

连接扩展目标行的列，工程关系把两表的记录关联起来，各表保留原行。

1. 在目标层打开 **图层属性 → 连接 → +**，选 **连接图层**、它的 **连接字段** 和本层 **目标字段**。两侧键类型要匹配。查找键重复时只显示首个匹配项。

2. 限定 **连接字段** 并将 **自定义字段名前缀** 设为 `j_`。无匹配时为 NULL。要保留快照，用 **字段计算器** 将 `"j_value"` 复制到新实体字段并保存编辑。

![键的对应关系](./assets/controls.svg)

3. 子键重复时打开 **工程 → 工程属性 → 关系 → 添加关系**。**被参照 (父级)** 用唯一键，**参照 (子级)** 用外键。

4. 打开父记录表单浏览子行。使用拖放表单时需放置关系控件。子表可用 **关系参照** 控件选择父记录。
