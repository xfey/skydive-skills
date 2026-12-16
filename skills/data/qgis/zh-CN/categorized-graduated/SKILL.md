---
name: qgis-categorized-graduated
title: "图层样式中的分类与渐进渲染"
description: "按离散键或数值区间分类，比较等间距、分位数与自然间断点。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["分类", "渐进", "等间距", "分位数", "自然间断点"]
sources:
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#categorized-renderer"
  - title: "QGIS 3.44 · 通用工具"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/general_tools.html#layer-styling-panel"
---

# 图层样式中的分类与渐进渲染

渲染器把字段或表达式映射到符号，分级边界保存在样式中。

1. 选中矢量层，按 **F7** 打开 **图层样式 → 符号系统**。**实时更新** 随调整重绘，关闭后可一次应用多项修改。

2. 用 **分类** 表示离散值。设 **值** 和色带，点 **分类**。双击色块改符号，双击图例文字改名称，保留原键值。

![同一分布的三种分级方法](./assets/controls.svg)

3. 选 **渐进** 后指定数值、**类别** 数与 **模式**。**等间距** 将值域等宽分段。**等数量（分位数）** 让各级行数接近，重复值可能造成不均。

4. **自然间断点（Jenks）** 减小级内差异。改模式后点 **分类**。跨图比较时可手改边界，让不同图层使用同一组断点。
