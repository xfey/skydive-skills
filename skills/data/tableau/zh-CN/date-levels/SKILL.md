---
name: tableau-date-levels
title: "日期部分、日期截断与缺失时段"
description: "跨年汇总同一时段，或保留时间顺序并显示轴上缺失的时段。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["日期部分", "日期值", "DATEPART", "DATETRUNC"]
sources:
  - title: "Tableau · 更改日期级别"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dates_levels.htm"
  - title: "Tableau · 连续日期"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dates_continuous.htm"
  - title: "Tableau · 日期函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_date.htm"
  - title: "Tableau · 显示或隐藏缺少的值或空行和空列"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/missing_values.htm"
---

# 日期部分、日期截断与缺失时段

日期胶囊菜单中有两处“月份”，二者的分组依据不同。

1. 拖日期到**列**。上方日期部分组的**月份**会跨年合并同月，`DATEPART('month',[Date])` 返回 1–12。

2. 下方日期值组的**月份**会保留年份。`DATETRUNC('month',[Date])` 返回当月起点，**确切日期**保留源精度。

![日期部分 · 日期值 · 确切日期](./assets/controls.svg)

3. 将截断日期设为**离散**可分列年月标题，设为**连续**则按时间间隔排列。仅切换蓝绿状态不一定改变日期级别。

4. 范围可推断时在日期标题或轴上选**显示缺失值**。`ZN` 可替换已有的 Null，无法创建不存在的记录。
