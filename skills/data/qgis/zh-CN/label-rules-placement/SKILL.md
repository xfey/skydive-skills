---
name: qgis-label-rules-placement
title: "基于规则标注与候选位置"
description: "分别控制点、线、面标注的文本、比例范围与位置优先级。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["基于规则标注", "位置", "点周围", "弯曲", "优先级"]
sources:
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#rule-based-labeling"
  - title: "QGIS 3.44 · 标注设置"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/style_library/label_settings.html#placement-tab"
---

# 基于规则标注与候选位置

标注规则决定哪些文字参与排布，可用空间和障碍物设置决定哪些能放下。

1. 按 **F7** 打开 **标注**。用 **单一标注** 时在 **值** 中选择字段 或输入 `coalesce("name","code")`。要分设条件与比例范围，选 **基于规则标注** 并点 **+**。

2. 在各规则里设置文字与 **位置**。**点周围** 尝试多个方向，**从点偏移** 按指定象限和偏移定位。

![按几何选择位置](./assets/controls.svg)

3. 线上用 **平行** 让直线字串顺线段方向，选 **弯曲** 让文字随线弯折。多边形可选 **水平** 保持文字水平。

4. 重合的过滤条件可提交多条标注。只需一条时让条件互斥。在标注工具栏切换 **显示未放置的标注** 定位冲突，再调整优先级或距离。
