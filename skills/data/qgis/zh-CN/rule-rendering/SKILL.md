---
name: qgis-rule-rendering
title: "基于规则的符号、嵌套过滤与比例可见性"
description: "叠加多条符号规则，区分规则比例范围和整个图层的可见范围。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["基于规则", "ELSE", "依赖可见比例", "过滤"]
sources:
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#rule-based-renderer"
---

# 基于规则的符号、嵌套过滤与比例可见性

同级规则可同时命中，同一比例下一个要素可能绘制多个符号。

1. 按 **F7**，在 **符号系统** 选 **基于规则**。点 **+** 添加规则，填图例名称，用 `"value" >= 10` 等表达式作 **过滤** 并设符号。

2. 把规则拖成子级，仅对通过父级条件的要素求值。父级只用于过滤时取消其符号。

![规则求值](./assets/controls.svg)

3. 选 **否则** 可接收其他有效同级规则均未命中的要素。给细节规则设比例范围，小比例尺时仍可保留基础符号。

4. **图层属性 → 渲染 → 依赖可见比例** 控制整层。设 **最小比例 (不含)** 为 1:50000、**最大比例 (包含)** 为 1:1000 时，1:10000 和 1:1000 可见，1:50000 隐藏。

5. 比例选择器中的画布按钮可把当前比例尺录为界限。展开按钮还可选用打印布局中地图项的比例尺。
