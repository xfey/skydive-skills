---
name: power-bi-hierarchy-sort
title: "层次结构与按列排序"
description: "按月份编号排列月份名称，控制下钻时是否保留父级分组。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["层次结构", "按列排序", "向下钻取", "月份排序"]
sources:
  - title: "在 Power BI 中将一列按另一列排序 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-sort-by-column"
  - title: "Power BI 中的折线图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-line-chart"
  - title: "使用钻取模式查看 Power BI 服务中的视觉对象 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/consumer/end-user-drill"
  - title: "了解星型架构及其对 Power BI 的重要性 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/guidance/star-schema"
  - title: "配置层次结构 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/training/modules/configure-semantic-model-power-bi/5-hierarchies"
---

# 层次结构与按列排序

每个显示标签只能对应一个同粒度的排序值。

1. 在同一张日期表建列 `MonthNo = MONTH('Date'[Date])` 和 `MonthName = FORMAT('Date'[Date], "MMM")`。

2. 在**报表视图**的**数据**窗格选 `MonthName` → **列工具 → 按列排序**，指定 `MonthNo`。图表按标签升序排列。

![按字母与按月份编号排序](./assets/controls.svg)

3. 年月标签另用一列 `YEAR('Date'[Date])*100 + MONTH('Date'[Date])` 排序。单独的月名跨年重复，不能对应多个年月键。

4. 要复用层次结构，在**数据**中右键单击年列创建层次结构，依次加入同表的季度、月列。只在单图中使用时，也可将三列依次放在 X 轴。

5. 下钻单个数据点只看该分支。转到下一级会合并各父级的同名项。展开一级则保留父级，可区分不同年份的同名月份。
