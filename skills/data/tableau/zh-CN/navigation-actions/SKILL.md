---
name: tableau-navigation-actions
title: "转到工作表与字段驱动的 URL 动作"
description: "通过标记跳转到工作簿内目标，或将字段值代入 URL。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["转到工作表", "转到 URL", "网页"]
sources:
  - title: "Tableau · 动作和仪表板"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_dashboards.htm"
  - title: "Tableau · URL 动作"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_url.htm"
  - title: "Tableau · 运行动作"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_running.htm"
---

# 转到工作表与字段驱动的 URL 动作

导航动作由标记触发，URL 动作还可把标记数据代入链接。

1. 选择**仪表板 → 动作 → 添加动作 → 转到工作表**，指定源工作表和一个目标。用**选择**配合**仅限单一选择**，或选**菜单**让用户主动跳转。

2. 要传递键值，另建映射该键的筛选动作。单独的导航动作只切换活动工作表。

![源标记 · 转到工作表 · 转到 URL](./assets/controls.svg)

3. 外部链接选**添加动作 → 转到 URL**，用**插入**添加源标记中的字段。对 URL 不支持的字符进行编码，允许多个值时指定分隔符。

4. 选择新浏览器标签页或仪表板**网页对象**。**悬停**可连续更新嵌入内容。选**菜单**时，动作名称就是工具提示链接。
