---
name: qgis-feature-capture
title: "用直线、流数字化与曲线采集要素"
description: "在同一草图中切换绘制方式，区分完成单个要素和保存图层编辑。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["线段数字化", "流数字化", "曲线数字化", "切换编辑模式", "添加点要素"]
sources:
  - title: "QGIS 3.44 · 编辑矢量要素"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/editing_geometry_attributes.html#adding-features"
  - title: "QGIS 3.44 · 属性表"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/attribute_table.html#editing-attribute-values"
---

# 用直线、流数字化与曲线采集要素

活动图层决定要素类型，采集方式决定中间顶点的放置方式。

1. 在可写图层用 **图层 → 切换编辑模式**。从数字化工具栏选择 **添加点要素**、**添加线要素** 或 **添加多边形要素**。点要素单击即可定位。

2. 线和面可选 **线段数字化**，逐次点击顶点。采集中按 **Backspace** 回退最近节点。**S** 可切换对已配置目标的捕捉。

![采集时的顶点放置方式](./assets/controls.svg)

3. 按 **R** 用 **流数字化** 沿指针轨迹采点。按 **⌘⇧G**（**Ctrl+Shift+G**）切到 **曲线数字化**，放置弧中间点和终点。数据源的支持情况决定能否保留真实曲线。

4. 右键结束线或闭合多边形。若弹出属性表单，填写并确认。用 **保存图层编辑** 将完成的要素写入源数据。
