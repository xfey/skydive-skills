---
name: power-bi-field-properties
title: "显示文件夹、汇总与数据类别"
description: "组织模型字段，设置默认汇总方式、显示格式与呈现方式。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["显示文件夹", "汇总", "数据类别", "图像 URL"]
sources:
  - title: "在 Power BI Desktop 中创建用于数据分析的度量值 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-measures"
  - title: "在 Power BI Desktop 中指定数据类别 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-data-categorization"
  - title: "在报表中的表、矩阵或切片器中显示图像 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-images-tables"
  - title: "使用 Power BI 中的聚合函数（求和、平均值等） | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/service-aggregates"
  - title: "向表或矩形图添加超链接 (URL) | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-hyperlinks-in-tables"
---

# 显示文件夹、汇总与数据类别

字段属性决定如何查找和使用值，格式字符串会保留底层数值。

1. 在**模型视图**选字段 → **属性 → 显示文件夹**。输入 `指标\比率` 建子文件夹，`指标;复核` 让同一对象在两处显示。

2. 选数值列，在**列工具**设置默认汇总。编码用**不汇总**，可累加的数量用**求和**。视觉对象的字段菜单可覆盖默认值。

![字段属性对显示的影响](./assets/controls.svg)

3. 比率度量值选百分比格式，设一位小数后 `0.125` 显示为 `12.5%`。

4. 在**列工具 → 数据类别**中为链接选 **Web URL**，为图片选**图像 URL**。图片地址需可直接访问。

5. 地图中分别指定城市和国家/地区类别。遇到重名城市可加上国家/地区，也可提供不汇总的经纬度。
