---
name: miro-erd-cardinality
title: "实体关系图、属性行与关系基数"
description: "将关系线接到整个实体，或直接指向参与关联的属性行。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["实体", "属性行", "一对多"]
sources:
  - title: "Miro for mapping & diagramming"
    url: "https://help.miro.com/hc/en-us/articles/4403634496402-Miro-for-mapping-diagramming"
  - title: "Connection lines"
    url: "https://help.miro.com/hc/en-us/articles/360017730733-Connection-lines"
---

# 实体关系图、属性行与关系基数

将关系线接到整个实体，或直接指向参与关联的属性行。

1. 在 `Shapes → All shapes → Manage shapes` 勾选 `ERD`，适用于商务版、企业版和教育版。将实体拖到画布上。

2. 按信息量选择一列、两列或三列的实体。除属性名外，还可用其他列标注键或数据类型。

3. 点实体上的 `+` 或用上下方的浮动面板插入属性行。启用隔行着色可沿同一行横向核对字段。

![实体 · 属性行 · 一对多](./assets/diagram.svg)

4. 概念关系可直接连接实体外框。需要指出具体关联字段时，从一端的属性行拖线到另一端的属性行。

5. 实体间的连线自动使用基数符号。分别设置起点与终点，短竖线表示一，乌鸦脚表示多，空心圆表示可选。
