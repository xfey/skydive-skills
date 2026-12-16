---
name: qgis-surface-interpolation
title: "高程样点的 IDW 与 TIN 插值"
description: "用距离加权或三角面生成连续格网并指定像元尺寸。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["IDW", "TIN", "插值", "像素大小", "断裂线"]
sources:
  - title: "QGIS 3.44 · 插值"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/interpolation.html"
---

# 高程样点的 IDW 与 TIN 插值

插值估算未采样处的值。即使格网很细，有效细节仍受采样分布限制。

1. 在 **数据处理 → 工具箱** 打开 **IDW插值**。选点层及数值属性或几何 Z，加入输入列表。用合适的投影 CRS 计算距离。

2. **距离系数P** 使权重正比于 `1 / d^P`。P = 2 时距离加倍，权重降为四分之一。幂越大，近点影响越强。

![从样点到像元](./assets/controls.svg)

3. 比较 IDW 与线性 TIN 时使用相同范围和像元尺寸。IDW 在样点凸包外仍可能给出估值，此时支撑样点都在一侧。

4. 用 **TIN插值** 建立三角网。线性插值得到平面三角面。可用断裂线让三角边沿突变处分布。三角网外没有面可供求值。

5. 同时设输出范围与像素大小。两个方向的尺寸减半，像元数约增至四倍。保存三角网输出可检查稀疏处的长三角形。
