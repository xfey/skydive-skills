---
name: qgis-raster-calculator
title: "栅格计算器的波段、掩膜与输出格网"
description: "在指定范围进行波段运算，选择写入磁盘或生成动态结果。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["栅格计算器", "栅格波段", "掩膜", "分辨率", "无数据值"]
sources:
  - title: "QGIS 3.44 · 栅格分析"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_raster/raster_analysis.html#raster-calculator"
---

# 栅格计算器的波段、掩膜与输出格网

计算器对每个输出像元求值。波段名在 `@` 后用从 1 开始的编号。

1. 打开 **栅格 → 栅格计算器**。双击 **栅格波段** 插入带引号名称。双波段差可写 `"grid@2" - "grid@1"`，把 grid 换成列表中的图层名。

2. 比较式 `"grid@1" >= 10` 对有效像元返回 1 或 0。另一波段乘该掩膜会把未命中的有效像元置零。零仍是数值，与 NoData 不同。

![阈值掩膜及运算结果](./assets/controls.svg)

3. 按参考层边界、行列数设置 **空间范围**、CRS 与 **分辨率**。分辨率不同时会用最近邻取样。需其他算法时先对齐格网。

4. 像元宽度等于横向跨度除以列数。正方形像元要求纵向跨度除以行数得到相同尺寸。

5. 选文件及格式保存结果。勾选 **创建动态栅格而不是将图层写入磁盘** 时从源波段动态求值，依赖源数据持续可用。
