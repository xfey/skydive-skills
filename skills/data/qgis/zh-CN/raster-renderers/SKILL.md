---
name: qgis-raster-renderers
title: "栅格色带、RGB 波段与对比度范围"
description: "把单波段映射到颜色，组合 RGB 或渲染高程阴影，保留原像元值。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["单波段伪彩色", "多波段彩色", "对比度增强", "山体阴影"]
sources:
  - title: "QGIS 3.44 · 栅格图层属性"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_raster/raster_properties.html#symbology-properties"
---

# 栅格色带、RGB 波段与对比度范围

栅格渲染器控制显示，栅格计算器仍读取原波段数值。

1. 选栅格，按 **F7** 打开 **符号系统 → 单波段伪彩色**。选波段、范围与色带后点 **分类**。**线性** 在色标间渐变，**离散** 分段着色，**准确** 只显示匹配值。

2. 用 **多波段彩色** 时按波段含义指定红、绿、蓝显示通道。改变通道顺序即可用相同像元生成不同合成图。

![栅格波段的显示映射](./assets/controls.svg)

3. 在 **对比度增强** 选 **伸展至极小极大**。在 **最小/最大值设置** 比较全范围和累计 2%–98% 裁剪，减弱极端值影响。用整个栅格的统计量固定拉伸范围。

4. **当前画布** 使用计算统计时的画布范围。**更新画布** 会随视图变化重算，平移后相同值可能改色。

5. 高程栅格可用 **山体阴影**。**方位角** 从北顺时针量，**海拔** 在此表示光源仰角。可实时转动光源，或把阴影叠到色带上。
