---
name: power-bi-storage-modes
title: "复合模型中的导入、DirectQuery 与双重存储"
description: "根据查询涉及的表和关系，判断数据来自缓存还是源端。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["获取数据", "导入", "DirectQuery", "双模式", "复合模型"]
sources:
  - title: "Power BI 语义模型中的表存储模式 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-storage-mode"
  - title: "在 Power BI 中使用复合模型 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-composite-models"
  - title: "在 Power BI Desktop 中获取数据 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/connect-data/desktop-data-sources"
---

# 复合模型中的导入、DirectQuery 与双重存储

存储模式按表设置。复合模型可以混用不同模式，也可以连接多个 DirectQuery 源。

1. 从**开始 → 获取数据**选择支持两种模式的连接器，如 SQL Server。输入服务器，在选表前选择**导入**或 **DirectQuery**。

2. 导入保留刷新时的快照。DirectQuery 将视觉对象请求转换为源查询，响应时间受缓存和源端延迟影响。

![同一数据源的维度查询路径](./assets/controls.svg)

3. 在**模型视图**选表，展开**属性 → 高级 → 存储模式**。改为导入后，在 Desktop 中可能无法切回。

4. 共享维度使用双模式（**Dual**）时，切片器可读缓存，与同源 DirectQuery 事实表联接时可在源端执行。刷新缓存以同步键值。

5. 跨源组的关系属于受限关系。分组结果可能缺少不匹配的键，可对照两侧的非重复键集。
