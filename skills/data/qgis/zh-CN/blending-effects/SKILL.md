---
name: qgis-blending-effects
title: "图层混合、要素混合与绘制效果"
description: "选择颜色合成的位置，控制阴影、发光和原图的绘制次序。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["要素", "图层", "绘制效果", "图层渲染", "正片叠底"]
sources:
  - title: "QGIS 3.44 · 矢量图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/vector_properties.html#layer-rendering"
  - title: "QGIS 3.44 · 通用工具"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/general_tools.html"
---

# 图层混合、要素混合与绘制效果

两个混合控件使用不同的背景。同层内部叠加与叠到底图上的效果可能不同。

1. 按 **F7** 打开 **符号系统 → 图层渲染**，用 **要素** 混合模式将各要素与本层已绘要素合成。重叠区可累积颜色。

2. 用 **图层** 模式把整层绘制结果与下方图层合成。图层不透明度控制整体，符号不透明度影响各个符号。

![颜色在何处合成](./assets/controls.svg)

3. **正片叠底** 使色调变暗，白色不起作用。**滤色** 使色调变亮，黑色不起作用。比较模式时保持基础不透明度一致。

4. 启用 **绘制效果** 并打开效果列表。把 **阴影** 放在原图下方并设置偏移和模糊，或用 **外发光** 在边缘生成无方向偏移的光晕。
