---
name: tableau-filter-highlight-actions
title: "仪表板筛选与突出显示动作"
description: "把源标记的键映射至目标，选择触发方式并定义清除选择后的结果。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["筛选动作", "突出显示动作", "选定的字段"]
sources:
  - title: "Tableau · 筛选动作"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_filter.htm"
  - title: "Tableau · 创建高级突出显示动作"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_highlight_advanced.htm"
  - title: "Tableau · 动作和仪表板"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_dashboards.htm"
---

# 仪表板筛选与突出显示动作

筛选改变目标成员范围，突出显示则让未匹配标记以灰淡颜色保留。

1. 用工作表的**用作筛选器**，或选**仪表板 → 动作 → 添加动作 → 筛选**。指定源与目标工作表，编辑自动生成的动作可缩小目标范围。

2. **悬停**用于预览，**选择**响应单击，**菜单**提供工具提示命令。可用时启用**仅限单一选择**忽略多标记选择。

![触发 · 筛选目标 · 清除选择](./assets/controls.svg)

3. 在**选定的字段**中明确配对源键与目标键。**所有字段**可能额外传递维度。清除选择时可选**保留筛选器**、**显示所有值**或**排除所有值**。

4. 需要强调时用**添加动作 → 突出显示**，按选定字段匹配。清除突出显示后其余标记恢复原色。
