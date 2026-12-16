---
name: power-bi-applied-steps-folding
title: "应用的步骤与查询折叠边界"
description: "逐步定位 Power Query 能交给数据源执行的转换。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["Power Query", "应用的步骤", "查询折叠", "查看本机查询"]
sources:
  - title: "Power BI Desktop 中的查询概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-query-overview"
  - title: "使用“应用的步骤”列表 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/applied-steps"
  - title: "查询折叠示例 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/query-folding-examples"
  - title: "Power BI Desktop 中的查询折叠指南 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/guidance/power-query-folding"
---

# 应用的步骤与查询折叠边界

每一步预览截至该步的结果。查询折叠将支持的操作合成源请求。

1. 选**开始 → 转换数据**，再选中查询。在**查询设置 → 应用的步骤**中依次点相邻步骤，对比结构和取值。

2. 有齿轮时可重新打开设置。删除或移动重命名步骤，可能导致下游步骤找不到列。

![部分折叠](./assets/controls.svg)

3. 在支持此功能的 SQL 连接上，右键单击步骤 → **查看本机查询**。检查生成的 SQL 是否只选所需列并包含筛选条件。

4. 若命令变灰，向前查找最后一个可用步骤。有些连接器始终不提供查询文本，不能只凭灰色命令断定折叠失败。

5. 在结果等价时，将可折叠的筛选移到本地转换前。导入可在本地完成后续处理，DirectQuery 表则要求查询可折叠。
