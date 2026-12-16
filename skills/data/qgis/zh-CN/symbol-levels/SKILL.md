---
name: qgis-symbol-levels
title: "符号层级与要素渲染顺序"
description: "分轮绘制线条外框，并按属性或表达式控制重叠要素的先后次序。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["符号层级", "要素渲染顺序", "简单线", "图层渲染"]
sources:
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#symbol-levels"
  - title: "QGIS 3.44 · 符号选择器"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/style_library/symbol_selector.html#line-symbols"
---

# 符号层级与要素渲染顺序

符号层级跨要素安排各符号组件的绘制轮次，要素排序决定记录先后。

1. 按 **F7** 进入 **符号系统**。下方用较宽的深色 **简单线**，上方用较窄的浅色线。常规绘制时后画的完整符号会盖住先前线条。

2. 打开 **高级 → 符号层级**，勾选 **启用符号层级**。所有外框设 0，内线设 1。小编号先画，交汇处内线连通。

![交叉线与要素次序](./assets/controls.svg)

3. 要排列完整要素，展开 **图层渲染** 并启用 **控制要素渲染顺序**。打开排序对话框选字段或表达式。

4. **升序** 让高值在上。按 `$area` 降序可让小面后画。加第二排序键区分同值，并指定空值绘制位置。
