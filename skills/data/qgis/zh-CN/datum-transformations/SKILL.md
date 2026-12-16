---
name: qgis-datum-transformations
title: "基准面变换与坐标运算格网"
description: "根据源和目标坐标系、覆盖范围、精度与本地格网选择变换。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["适用区域", "格网改正", "坐标运算", "变换", "CRS和转换"]
sources:
  - title: "QGIS 3.44 · 坐标参照系"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_projections/working_with_projections.html#datum-transformations"
  - title: "QGIS 3.44 · QGIS 配置"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/qgis_configuration.html#transformations-properties"
---

# 基准面变换与坐标运算格网

同一对 CRS 可能有多种有效运算，标称精度最高的运算可能只适用局部区域。

1. 打开 **工程 → 工程属性 → 变换**。添加一对坐标系，以图层 CRS 为源，以地图或输出 CRS 为目标。

2. 用完整数据范围对照适用区域，在覆盖全区的运算中比较以米表示的精度。未知精度不能当作零误差。

![选择坐标运算](./assets/controls.svg)

3. 查看灰色的格网运算以定位缺失资源。若有下载按钮，安装所需格网后重新选择该运算。

4. 允许在格网外使用其他运算时才启用回退。工程设置可覆盖 **设置 → 选项 → CRS和转换 → 坐标转换** 中的应用默认值。
