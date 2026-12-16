---
name: tableau-incremental-refresh
title: "增量刷新与历史回刷窗口"
description: "设置增量边界，替换同值行或重载近期的数据提取记录。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["Hyper", "增量刷新", "日期范围"]
sources:
  - title: "Tableau · 刷新数据提取"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/extracting_refresh.htm"
  - title: "Tableau · 提取数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/extracting_data.htm"
---

# 增量刷新与历史回刷窗口

完全刷新重建快照，增量刷新则将新值与已存最大值比较。

1. 编辑数据提取。选**所有行**，关闭聚合并启用**增量刷新**。在**使用列标识新行**中选择递增 ID 或写入时间。

2. 未设日期窗口时展开**高级设置**。严格大于最大值时只追加新行，包含等值时先替换边界上的旧行，再载入该键的记录。

![追加 · 替换边界 · 回刷区间](./assets/controls.svg)

3. 日期键可设**刷新的最小日期范围**，如 14 天，同时读取近期更正和新增行。更早的修改需要扩大窗口或完全刷新。

4. 选**数据 → [数据源] → 数据提取 → 刷新**。在**历史记录**中查看刷新类型与新增行数。表结构改变后需完全刷新。
