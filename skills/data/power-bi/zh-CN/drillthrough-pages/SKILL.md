---
name: power-bi-drillthrough-pages
title: "钻取筛选器、附加上下文与返回按钮"
description: "将所选键传给明细页，控制一并传递的其他筛选条件。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["钻取", "钻取筛选器", "返回按钮"]
sources:
  - title: "Power BI报表中的钻取：导航到详细见解 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-drillthrough"
  - title: "使用报表页钻取 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/guidance/report-drillthrough"
  - title: "在 Power BI 报表中创建和配置按钮 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-buttons"
  - title: "在 Power BI 中向报表添加筛选器 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-report-add-filter"
---

# 钻取筛选器、附加上下文与返回按钮

钻取进入另一报表页，向下钻取则在同一视觉对象中切换层级。

1. 在新明细页选中空白画布。从**数据**拖入键列，放在**可视化效果**的钻取筛选区域。Power BI 自动添加返回按钮。

2. 添加能沿关系受该键筛选的明细视觉对象。来源视觉对象使用模型中同一个字段，粒度保持一致。

![传到明细页的上下文](./assets/controls.svg)

3. 开启保留所有筛选器的选项，年份等来源条件会随键传递。关闭后只传递指定的钻取字段，目标页自身的筛选仍生效。

4. 在来源页右键单击数据点 → **钻取** → 目标页。若目标缺失，检查字段是否相同以及聚合是否移除了键。

5. 若改用按钮，启用**操作**，类型选**钻取**并指定目标。先选匹配的数据点，再在 Desktop 中按住 `Ctrl` 单击。用返回按钮回到来源页。
