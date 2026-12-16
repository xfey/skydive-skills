---
name: power-bi-types-locale
title: "列类型与区域设置转换"
description: "按源数据的日期和小数写法解析文本，保留标识符的前导零。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["Power Query", "数据类型", "使用区域设置"]
sources:
  - title: "Power Query中的数据类型 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/data-types"
  - title: "Power BI Desktop 中的查询概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-query-overview"
---

# 列类型与区域设置转换

类型转换会解析原值。模型中的格式只改变显示方式。

1. 在**开始 → 转换数据**中查看列头类型图标及自动生成的**已更改的类型**步骤。

2. 若自动检测丢失前导零，编辑或删除第一次转换，在原始字符仍完整时将标识符设为文本。

![同一文本的不同解析结果](./assets/controls.svg)

3. 右键单击源列 → **更改类型 → 使用区域设置**。日/月/年字符串可配合**日期**和**英语（英国）**。

4. 遇到小数逗号时，选择**十进制数**及源区域。**固定十进制数**保留四位小数。

5. 用**添加列 → 日期**分别提取日与月。若两者都不超过 12，转换成功也可能颠倒月日。
