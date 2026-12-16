---
name: power-bi-field-parameters
title: "字段参数切换动态轴与度量值"
description: "用两个独立切片器切换同一视觉对象的分组与值字段。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["字段参数", "动态轴", "NAMEOF", "度量值切换"]
sources:
  - title: "使用字段参数让报表读取者更改视觉对象 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-field-parameters"
  - title: "Power BI中的切片器概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-visualization-slicers"
---

# 字段参数切换动态轴与度量值

字段参数将模型字段引用放入视觉对象，显示名和顺序保存在生成的表中。

1. 打开**建模 → 新建参数 → 字段**。命名轴参数，添加维度列。拖动条目调整顺序并修改显示名。

2. 添加切片器，把参数拖到图表 X 轴。再用显式度量值创建第二个参数，放到数值轴。

![两个独立选择器](./assets/controls.svg)

3. 生成的 `("Year", NAMEOF('Date'[Year]), 0)` 依次为标签、字段引用和顺序号。各项的这三种值都应唯一。

4. 单选一次切换一个字段，多选维度可形成层次结构。清空选择等同于选中所有字段。

5. 钻取或工具提示的关联应使用底层字段。实时连接需先添加本地模型才能创建参数。
